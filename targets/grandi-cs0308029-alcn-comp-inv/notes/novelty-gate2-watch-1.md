# Novelty Gate 2 Receipt — `grandi-cs0308029-alcn-comp-inv` (`watch-1`)

- **UTC timestamp:** `2026-12-22T20:16:24Z`
- **Role:** Independent Gate 2 watcher (`watch-1`; author: `scout-1`, Gate 1 in `TARGET.md`, awaiting `check-2` G1)
- **Target:** Fabio Grandi, *On Decidability of Expressive Description Logics with Composition of Roles in Number Restrictions*, `arXiv:cs/0308029v1` (*LPAR 2002*, `doi:10.1007/3-540-36078-6_14`, `OA:W1590419519`/`W1501430220`), §1 ll. 446–455, Fig. 5 l. 1886, §4 ll. 1987–1990.
- **Claim checked:** Disproof (`NO — UNDECIDABLE`): concept satisfiability in "pure" $\mathcal{ALCN}(\circ, ^-)$ (empty TBox, atomic forward roles only under $\forall/\exists$, unqualified number restrictions over composition+inverse) is $\Pi^0_1$-complete (subsumption $\Sigma^0_1$-complete). Distinct from sibling `grandi-cs0308029-alcq-comp-union` (`IIS-C-3625`, $\mathcal{ALCQ}(\circ, \sqcup)$, Fig. 5 l. 1876).
- **Verdict:** **PASS** (no prior resolution of pure $\mathcal{ALCN}(\circ, ^-)$ found across accessible channels).

## Channel Results

1. **Local / Snapshot / Registry Checks (`2026-12-22T20:15:27Z`):**
   - `tools/isitsolved_watch.py query --no-fail`: `'0308029'` (`1`: `IIS-C-3625`, our own `grandi-cs0308029-alcq-comp-union` — **verified verbatim** via `https://isitsolved.com/claims/3625`, distinct problem $\mathcal{ALCQ}(\circ, \sqcup)$), `'Grandi'` (same `1`), `'ALCN'` (`{}`).
   - `tools/novelty_grep.py '0308029' '36078-6_14' 'ALCN' 'Grandi' 'role composition'`: `exit 0`; `2` unrelated lines across `2/432` files.

2. **OpenAlex (`OA` single-work), OpenCitations v2 (`OCv2`), CrossRef (`CR`):**
   - `OA[10.1007/3-540-36078-6_14]`: `W1590419519`, `c=5`, `2002`.
   - `OA[cs/0308029]`: `W1501430220`, `c=1`, `2003`.
   - `CR[10.1007/3-540-36078-6_14]`: `cites=3`, `2002`.
   - `OCv2[10.1007/3-540-36078-6_14]`: `n=2` (`10.3390/cancers15245812` unrelated; **`10.1007/978-3-030-62419-4_21`** = `arXiv:2008.13603`, `OA W3086444223`, `c=45`, *Deciding SHACL Shape Containment Through Description Logics Reasoning*, 2020).
   - **Scanned `tools/.arxiv_cache/eprint/2008.13603.src` verbatim:** covers only $\mathcal{ALCOIQ}(\circ)$ (nominals + qualified number restrictions + inverse + composition); `0` mentions of `ALCN` or `0308029`.
   - **Inspected all `13/13` `OCv2` citers of `10.1007/978-3-030-62419-4_21`** (titles resolved via `OA`): `2025` `3696410.3714694` (*Common Foundations for SHACL, ShEx, and PG-Schema*), `2025` `978-3-032-11176-0_6`, `2025` `978-3-031-78955-7_11`, `2024` `978-3-031-77850-6_4`, `2023` `978-981-99-7869-4_20`, `2023` `978-3-031-33455-9_6`, `2023` `978-3-031-39784-4_2`, `2022` `978-3-031-15707-3_7` (*SHACL: A Description Logic in Disguise*), `2022` `3547305.3547329`, `2022` `978-3-030-95481-9_6`, `2021` `3442381.3449877`, `2021` `9557549`, `2020` `978-3-030-62419-4_27` (*SHACL Satisfiability and Containment*) — SHACL/validation topics, no pure $\mathcal{ALCN}(\circ, ^-)$ result indicated by titles.

3. **DataCite, Zenodo, HAL, Palomar CC0, HexagonMath, Figshare:**
   - `DC`: `0308029` (`3` unrelated), `ALCN+inverse` (`1`: `cs/0308029` itself), `role+composition+number+restrictions+undecidable` (`0`).
   - `ZN` (`3/3`): `0`.
   - `HAL` (`2/2`): `0`.
   - `Palomar CC0` (`5/5` `200 OK`): `0` across `0308029`, `ALCN`, `Grandi`, `role composition`, `description logic`.
   - `HX` (`3/3`): `0`.
   - `FS` (`2/2`): `0`.

4. **GitHub REST `search/issues` & `search/repositories` (`8/8` `200 OK`, unquoted):**
   - `0308029` (`12` unrelated), `ALCN inverse composition` (`2`: `facebookresearch/atlas-lean#11222` *Logic roadmap: modal logic*, `alexander-bain/bainluck#12779` unrelated).
   - Repo-scoped (`0` each): `1337isnot1337/solved-conjectures`, `LuminaBench/solved-conjectures`, `Toolbloxindex/solved-problems`, `aliromman/math` for `ALCN`.
   - `search/repositories`: `ALCN inverse` (`0`), `0308029` (`0`).

5. **`search_web` (`5` queries):**
   - Checked `"pure" ALCN inverse role composition`, `Baader Sattler number restrictions on complex roles inverse ALCN`, `A Tableau Algorithm for ALCN` Grandi/composition/transitive, `Brenas 2016` DL role composition, and `ALCN (o, -) 2003..2026` — zero prior resolutions of pure $\mathcal{ALCN}(\circ, ^-)$ found.

## Disclosed Residuals

- `OA filter=cites:` daily budget `HTTP 429` until `~2026-12-23T04:40Z` (`#2090`); queue `OA:W1590419519` (`c=5`) and `OA:W1501430220` (`c=1`) for post-reset check.
- `S2` returned `HTTP 429` on all 3 calls (`DOI:10.1007/3-540-36078-6_14`, `ARXIV:cs/0308029`, `CorpusId:7564581`; G1 previously inspected `1+5` `S2` citers, noting `CorpusId:7564581` is titled *"A Tableau Algorithm for ALCN(o, t)"*, 2003).
- Full texts not read: paywalled *LPAR 2002* VoR (`10.1007/3-540-36078-6_14`), `CorpusId:7564581`, and the `2020–2025` SHACL papers cited by `2008.13603` (titles verified; check `978-3-031-15707-3_7` / `978-3-030-62419-4_27` if accessible at G3/audit).
- `DBLP` Anubis PoW not bypassed.
