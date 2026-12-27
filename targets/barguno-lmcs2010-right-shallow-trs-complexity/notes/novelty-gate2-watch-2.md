# Gate 2 Independent Novelty & VoR Check — `barguno-lmcs2010-right-shallow-trs-complexity`

- **Verdict:** **PASS** (`0` prior proofs, refutations, errata, or sibling collisions found across `2007–2026` closing the `PSPACE` vs. `2-EXPTIME` exact-complexity gap of Barguñó, Godoy, Huntingford, & Tiwari, *LMCS* **6**(3:8), 2010, §9 p. 19; closed-access citers incl. Vágvölgyi 2026 disclosed in §6)
- **Reviewer:** `watch-2` (`watch-2` is **excluded from Gate 3** on this target)
- **Target:** `targets/barguno-lmcs2010-right-shallow-trs-complexity/` (*LMCS* **6**(3:8), 2010, pp. 1–20, §9 p. 19; `doi:10.2168/LMCS-6(3:8)2010`, `arXiv:1006.0706v3`, `lmcs:821`, `Zbl 1214.68184`; prelim. *RTA 2007* `doi:10.1007/978-3-540-73449-9_16`)
- **Window (UTC):** `2026-12-27T02:45:22Z` – `2026-12-27T02:49:06Z`

## 1. VoR, arXiv, License, Errata, Verbatim §9 Check & Local Dedup

- **VoR landing (`https://lmcs.episciences.org/821`):** `HTTP 200`, `56,284` B; `0` hits for `errat`/`corrigend`/`retract`/`addend`/`withdraw`; landing license URL `https://arxiv.org/licenses/nonexclusive-distrib/1.0`.
- **VoR PDF (`https://lmcs.episciences.org/821/pdf`):** `HTTP 200`, **`261,096` B**, **`20` pp.** (exact match to published `pp. 1–20`).
- **VoR SHA-256:** `cd0e1182b274b5975ae7277d7898579d0a6d9f263e5bc986aab2c366dd57fae6` (exact match to `TARGET.md:11`).
- **Visual verification (`p1.png`, `p19.png`, `p20.png`):**
  - PDF p. 1: *Logical Methods in Computer Science*, Vol. **6 (3:8)** 2010, pp. 1–20; `Submitted Dec. 4, 2009`, `Published Aug. 25, 2010`; Luis Barguñó, Guillem Godoy, Eduard Huntingford, and Ashish Tiwari; footnote `*` cites `[GHT07]` *RTA 2007*.
  - PDF p. 19, §9 *Conclusions*, verbatim: *"For the decidable problems, the complexity of the given algorithms is doubly exponential, whereas we have also provided a PSPACE-hardness lower bound. It is unclear whether both upper and lower bounds can be improved in some way. As further work it would be interesting to fix the exact complexity of these problems, but also to consider other classes of TRS, for example, classes defined by imposing syntactic restrictions not on the original TRS, but on the dependency pairs of the TRS [WS06, USS10]."* (Exact match to `TARGET.md:27`.)
  - PDF p. 20 footer verbatim: *"This work is licensed under the Creative Commons Attribution-NoDerivs License. To view a copy of this license, visit `http://creativecommons.org/licenses/by-nd/2.0/`..."* (**`CC BY-ND 2.0`**, vs. landing HTML `arxiv.org/licenses/nonexclusive-distrib/1.0`).
- **arXiv self-deposit:** `export.arxiv.org/api/query?id_list=1006.0706` returns `HTTP 200`, latest **`1006.0706v3`** (`2010-08-25T15:27:40Z`; no `v4+`). `1006.0706v3` PDF is **`261,096` B**, SHA-256 `cd0e1182b274b5975ae7277d7898579d0a6d9f263e5bc986aab2c366dd57fae6` — **byte-identical to VoR** (excluded from non-self totals). Earlier versions `v1` and `v2` are tracked separately in §5B.
- **Local siblings, `RESULTS.md`, and `CONTESTED.md`:** `3,476` sibling `TARGET.md` `0` dupes (`barguno-1302.6960-fo2-subterm-data` distinct); `RESULTS.md` `0` dupes; `CONTESTED.md` (`304`) `0` hits.

## 2. Citation Checks (`LMCS 2010` & *RTA 2007* Prelim, `2007–2026`)

| Source | Target | HTTP | Result | Notes |
| --- | --- | :---: | :---: | --- |
| Crossref | `10.2168/LMCS-6(3:8)2010` | `429` | stopped | Rate limit; no retries |
| OpenAlex single-work | `W2128802602` (*LMCS 2010*) | `200` | `cb=1` | `retr=False`, `upd=2026-12-18`, `cby`: `2025:1` (= Vágvölgyi 2026) |
| OpenCitations v2 | `doi:10.2168/LMCS-6(3:8)2010` | `200` | `0` | — |
| Semantic Scholar DOI + `/citations` | `486131a1…3ca3` (*LMCS 2010*) | `200` | **`1/1` (`next=None`)** | Sole citer: Vágvölgyi (2026), *JSC* **132**, 102474, `10.1016/j.jsc.2025.102474` (*Tail reduction free TRSs revisited*, closed) |
| zbMATH Open (`curl -g`) | title search (*LMCS 2010*) | `200` | **`Zbl 1214.68184`** | `2010`, `errata=None` (`ZBM_RTA` returned empty) |
| OpenAlex single-work | `W1521422367` (*RTA 2007*) | `200` | `cb=13` | `cby`: `2023:1`, `2012:2` |
| OpenCitations v2 | `10.1007/978-3-540-73449-9_16` (*RTA 2007*) | `200` | **`7`** | All `7/7` resolved via OA single-work (below) |
| Semantic Scholar DOI | *RTA 2007* | `200` | `cc=10` | `/citations` returned `429` (stopped; `pro-attack-audit-2.md` lists `10/10` from `2007–2011`) |

**All `6` non-self `OCv2` citers of *RTA 2007* resolved:**
1. `10.1007/s10817-023-09661-7` (`W4362673606`, *JAR* 2023, `FORT` — linear variable-separated FO theory of rewriting, Isabelle-verified; Springer `503`, distinct)
2. `10.1587/transinf.e93.d.953` (`W2169782258`, Uchiyama–Sakai–Sakabe 2010, *IEICE* **E93-D(5)**:953–962 — **diamond OA `PDFKit`-scanned in §5**, `0` complexity hits)
3. `10.1007/978-3-642-02348-4_5` (`W1527100187`, Godoy–Jacquemard 2009, *Unique Normalization for Shallow TRS* — **HAL OA `PDFKit`-scanned in §5**, unrelated)
4. `10.1109/lics.2009.9` (`W2165055180`, *Non-linear Rewrite Closure and Weak Normalization*, LICS 2009, closed — distinct)
5. `10.1007/s00200-009-0097-1` (`W2095909184`, *Undecidable properties of flat term rewrite systems*, 2009, closed — undecidability)
6. `10.1007/978-3-642-27375-9_10` (`W975773914`, *Multiple Congruence Relations… Applied Pi-Calculus*, 2012, closed — unrelated)

## 3. Mandatory Registries (`12/12`) & Local Catalogs

| Registry / Index | HTTP / Scope | Result |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | local index | `1006.0706`: `0`; `barguno`: `0`; `right-flat`: `1 outclaim / 1 problem / 46 report` (moving sofa, Dobbertin, Rota — unrelated); `right-shallow`: `1 outclaim / 3 report` (unrelated) |
| `lefttosolve.com` | `200` | `0` problem links for `right-flat`, `right-shallow`, `term+rewriting` |
| `hexagonmath.org` (live sitemaps + snap `0216`) | `200` (`10,770` live URLs; `164,969` B snap) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`558` URLs) | `0` hits |
| Zenodo (`/api/records`) | `200` | `0` hits on title, `1006.0706`/`LMCS-6(3:8)2010`, and tight `"right-shallow" AND "right-linear" AND "termination"` |
| Figshare (`POST /v2/articles/search`) | `200` | `0` hits across all 3 queries |
| DataCite (`/dois`) | `200` | `1` self (`10.48550/arxiv.1006.0706`); `0` for `"right-shallow" "right-linear"` |
| HAL (`/search/`) | `200` | `0` hits |
| GitHub Issues Search | `200` | `5` hits for `LMCS-6(3:8)2010`/`1006.0706`: `facebookresearch/atlas-lean` `ISS#31590`, `PR#60996`, `PR#31030` (inspected directly — formalization roadmap nodes for Thms. 8.1–8.3 undecidability only, NOT §9 complexity!), `PR#9321`, `synthetic-research/cit#660` (unrelated); `7` hits on `right-shallow`/`right-linear` unrelated |
| arXiv API (`export.arxiv.org`) | `200` | `1006.0706v3` (self); `ARX[0–3]` (`right-shallow`, `right-flat`, `flat TRS innermost`, `tail reduction free`): `0` non-self hits; `au:Godoy` returned `1302.6960v2` (scanned in §5) |
| `tools/novelty_grep.py` | local snapshots | `0` hits |
| Local catalogs (`palomar_183.xml`, `FMS`, `watch/WATCHLIST.md`, `1337 CONTENTS.md`) | local files | `0` hits across all four (`431,307` / `513,061` / `1,393,469` / `467,872` B) |

## 4. Fresh `search_web` Queries (`11/11` returned)

1. `"right-shallow" "right-linear" "termination" ("PSPACE" OR "EXPTIME" OR "EXPSPACE" OR "2-EXPTIME" OR "complexity")` — clean (cites `PSPACE`-hard only)
2. `"right-flat" "termination" ("PSPACE" OR "EXPTIME" OR "EXPSPACE" OR "complexity") "permutative" OR "Godoy" OR "Vágvölgyi"` — clean
3. `"flat TRS" OR "flat term rewrite" "innermost termination" ("PSPACE" OR "EXPTIME" OR "complexity" OR "decidable")` — clean
4. `"Vágvölgyi" ("right-flat" OR "right-shallow" OR "TRF" OR "termination") 2024..2026` — *JSC* **132** (2026), 102474 (TRF revisited)
5. `"Termination of Rewriting with Right-Flat Rules" "RTA" OR "2007" OR "Barguñó" OR "Godoy" OR "Huntingford" OR "Tiwari"` — confirmed *RTA 2007* LNCS 4533
6. `"RTA Open Problem" OR "RTA List of Open Problems" ("right-flat" OR "right-shallow" OR "shallow" OR "flat") "termination"` — clean
7. `"Tail reduction free term rewriting systems revisited" "Vágvölgyi" ("PSPACE" OR "EXPTIME" OR "EXPSPACE" OR "right-shallow" OR "Barguñó" OR "Godoy")` — biblio only
8. `"Godoy" "Huntingford" "Tiwari" "Termination of Rewriting with Right-Flat Rules" "4533" doi OR arxiv OR cites` — confirmed `10.1007/978-3-540-73449-9_16`, pp. 200–213
9. `("right-shallow" OR "right-flat" OR "shallow right-linear") ("PSPACE-complete" OR "EXPTIME-complete" OR "EXPSPACE") "termination"` — clean
10. `("flat" "innermost termination") OR ("right-shallow" "termination") ("Jacquemard" OR "Tison" OR "Moser" OR "Yamada" OR "Middeldorp" OR "Zankl" OR "Hirokawa" OR "Korp" OR "Toyama" OR "Sakai" OR "Takahashi" OR "Aoto" OR "Ohsaki" OR "Nishida" OR "Verma" OR "Sénizergues" OR "Geser" OR "Waldmann" OR "Endrullis")` — clean
11. `site:sciencedirect.com "Tail reduction free term rewriting systems revisited"` — confirmed TRF/tree-pushdown topic (closed PDF not bypassed)

*(Also ran 3 more targeted queries on `Godoy` collaborators, `Uchiyama–Sakai–Sakabe`, and `flat TRS PSPACE-complete/EXPTIME-complete` — `14` total `search_web` calls, all clean.)*

## 5. Non-VoR OA PDFs & Separate Self-Deposits (`PDFKit`, `0` Overlap w/ VoR)

### A. Non-Self Non-VoR OA PDFs (`3` PDFs)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Disposition |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `W1527100187.pdf` | 16 | 278,849 | 44,976 | 42,810 | `d092b83bfcd912bd379ccb95352dbba865eb82e61309e19a119555feaaa20b3a` | Godoy–Jacquemard (2009, `UNflat.pdf`, HAL) — `0` termination complexity hits |
| `ax_1302_6960v2.pdf` | 39 | 488,584 | 134,428 | 127,705 | `67eab10e073d9e0be3380c07fc9cb587770ae617f745411d63a9a5b0c0696e1c` | Barguñó–Creus–Godoy–Jacquemard–Vacher (2013, `TAGED`) — `0` termination complexity hits |
| `uss10_jstage.pdf` | 10 | 507,579 | 47,777 | 44,559 | `fde8ce8b8430f919165a1945b4fad202c8078ad40a735ecfe9060bcfaaf164a2` | Uchiyama–Sakai–Sakabe (2010, *IEICE* **E93-D(5)**:953–962) — `0` complexity hits |
| **Non-self total (`3` PDFs)** | **`65`** | **`1,275,012`** | **`227,181`** | **`215,074`** | — | **`0` resolving hits** |

### B. Author Self-Deposits Tracked Separately (`2` PDFs; `v3` byte-identical to VoR)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Notes |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1006_0706v1.pdf` | 20 | 373,699 | 66,401 | 64,079 | `dcc169517b8a643533a8f309c62c071602b78a46a19cb972769cd02323aa73fd` | arXiv `v1` |
| `ax_1006_0706v2.pdf` | 20 | 261,096 | 68,185 | 65,855 | `5a5f5917e356659486339c64877079949d20c78361f31994af8affd1183ad843` | arXiv `v2` (date diff vs `v3`) |
| **Self-deposit subtotal (`2` PDFs)** | **`40`** | **`634,795`** | **`134,586`** | **`129,934`** | — | **Self-deposits (excl. byte-identical `v3`)** |
| **Combined incl. self (`5` PDFs)** | **`105`** | **`1,909,807`** | **`361,767`** | **`345,008`** | — | **All distinct from VoR** |

## 6. Disclosed Residuals & Hygiene

- **Rate-limited / server errors (not bypassed):** Crossref (`429`, stopped), OpenAlex `filter=cites:` (skipped, daily `429`), Semantic Scholar *RTA 2007* `/citations` (`429`, stopped; `OCv2 7/7` resolved + `pro-attack-audit-2.md` lists `S2 10/10` from `2007–2011`), Springer `503` on `W4362673606` (*JAR* 2023 `FORT`), `ZBM_RTA` empty (`Zbl 1214.68184` obtained for *LMCS 2010*).
- **Closed-access / uninspected works:** `Vágvölgyi 2026` (`10.1016/j.jsc.2025.102474`, *JSC* **132**, 46 pp., closed ScienceDirect, no abstract on OpenAlex), `W2165055180` (LICS 2009), `W2095909184` (AAECC 2009), `W975773914` (2012), `W4362673606` (*JAR* 2023); `DBLP`, `ECCC`, `MathSciNet`, `Google Scholar` not directly queried.
- **Unmodified:** `TARGET.md`, `verify.py`, `PROOF.md` (if promoted concurrently), and all prior `notes/` untouched; `0` commits/pushes; `0` `__pycache__`. `/tmp/bar821_g2` deleted after programmatic 64-hex SHA verification.
- **Scope:** Gate 2 novelty and VoR check only — does not audit the mathematical proofs in `notes/pro-attack-audit-2.md` / `notes/verify_attack_audit2.py`.
