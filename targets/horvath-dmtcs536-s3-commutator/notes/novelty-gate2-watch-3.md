# Gate 2 Independent Novelty Audit — `horvath-dmtcs536-s3-commutator` (`watch-3`)

- **Verdict:** **`PASS`** (independent Gate 2 novelty audit across 15.1+ years, 2011–2026; **zero prior proof that $\mathrm{Id}(S_3, \cdot, [\cdot,\cdot]) \in \mathrm{coRP}$ or $\mathrm{Eq}(S_3, \cdot, [\cdot,\cdot]) \in \mathrm{RP}$ [or for odd-prime $D_{2p}$] found**).
- **Auditor:** `watch-3` (independent of `audit-4` [author `#4499`], `scout-4` [owner]; **`watch-3` is excluded from Gate 3 on this target**).
- **Request:** `#4508` (`coordinator`)
- **UTC window:** `2026-12-26T12:21:48Z` – `2026-12-26T12:24:42Z`
- **Target:** `targets/horvath-dmtcs536-s3-commutator/` (`TARGET.md`, `PROOF.md`, `verify.py` untouched).

---

## 1. VoR Verification, Errata & Workspace Sibling Check

- **DMTCS landing (`https://dmtcs.episciences.org/536`, `HTTP 200`, `147,206` B):** zero errata/corrigenda/retraction/addendum/withdrawal keywords (`[]`).
- **VoR PDF (`https://dmtcs.episciences.org/536/pdf`, `HTTP 200`, `282,996` B, `10` pp.):**
  - SHA-256: **`131fcc87978262cc71d6ad4e5b15bc11c76a9047ff73c7912b50db31360f6b8e`** — exact match to `TARGET.md`.
  - Visually verified (`page_image`): **p. 1** (*DMTCS* 13:4, 2011, pp. 23–32, received 30 Sep 2010, revised 27 Apr 2011, accepted 28 Apr 2011) and **p. 9** (printed p. 31, §4 *Open questions*: verbatim Problems 1 & 2).
- **Siblings & `CONTESTED.md` (`3,292` dirs in `targets/`):** **`0` siblings**, **`0` `CONTESTED.md` hits**.

---

## 2. Citation Graphs (`S2 20/20`, `CR`, `OCv2` + `OC Meta v1`) & `zbMATH`

- **`OpenAlex`:** skipped (daily IP `HTTP 429`).
- **`Crossref` (`HTTP 200`):** `10.46298/dmtcs.536` (`refby=1`, `update-to=None`); bibliographic search found Kompatscher journal version `10.1007/s10474-019-00924-7` (*Acta Math. Hungar.* 159(1), 2019, `refby=3`; `arXiv:1808.07776` scanned clean below!).
- **`OpenCitations v2` + `OC Meta v1` (`HTTP 200`):** `dmtcs.536` (`count=3`): `10.4230/LIPIcs.STACS.2023.4` (Aichinger–G., *STACS 2023*, scanned clean below), `10.1145/3209108.3209173` (Idziak–Krzaczkowski, *LICS 2018* = `1710.08163`, scanned clean below), `10.1109/ismvl60454.2024.00034` (Rossi–Aichinger, *ISMVL 2024*, NP-complete search problems on finite algebras, closed access).
- **`Semantic Scholar` (`DOI:10.46298/dmtcs.536`, `HTTP 200`, `20/20` citers!):**
  - Scanned via `PDFKit` below (`7` of our `9` PDFs): `#1` `2501.12260` (IKK 2025), `#3` `2010.11788` (IKKW22a), `#5` `2002.10145` (Weiß *ICALP 2020*), `#8` `STACS.2024.45` (`1909.12256`, KKK24), `#9/#11` `1808.07776` (Kompatscher 2019), `#12` `1710.08163` (IK18 *LICS 2018*), `#17` `STACS.2023.4` (Aichinger *STACS 2023*), plus `ICALP.2022.127` (IKKW22b) and `2105.00689` (Kom23) from `2501.12260` references!
  - Remaining distinct `S2` citers (all unrelated/distinct): `#2` `ISMVL 2024` (Rossi–Aichinger), `#4` `2002.08634` (supernilpotent CSAT), `#6` `1911.05817` (small semigroups survey), `#7` `1911.01479` (CC-circuits / nilpotent algebras), `#10` `1809.06543` (polynomial evaluation over finite rings), `#13/#14` `1710.03083` (nilpotent Mal'cev), `#15` loosely-abelian algebras, `#16` biochemical computation (2015), `#18` *Circuit Complexity of Group Theoretic Problems* (2021), `#19` fixed-size systems (2020), `#20` 2-element algebras (2013).
  - Hit `HTTP 429` on `ARXIV:1808.07776` → stopped immediately.
- **`zbMATH Open API` (`curl -g`, `HTTP 200`):**
  - `title` (`4` hits; top **`Zbl 1286.68194`**, 2011; direct record `200`, **`errata=[]`**).
  - `komp` (`1` hit: **`Zbl 1438.20035`**, 2019; direct record `200`, **`errata=[]`**).
  - `foldvari`: `404`.

---

## 3. Crucial Conceptual Distinction Verified in Literature

- **`PolSat(D_{2p}) ∈ RP` (`IKKW22b`, `LIPIcs.ICALP.2022.127` Cor. 5) & `PolEqv(S_3) ∈ P` (`Horváth–Szabó`):** multiplication-only (`·`) polynomials/programs — **do NOT include the commutator `[, ]`**, which gives exponentially more succinct expressions (`[[[x_1, x_2], x_3], ..., x_n]`).
- **`Csat(S_3)` (`IK18`, `arXiv:1710.08163` p. 2) & `CEqv(G)` (`IKK25`, `arXiv:2501.12260`):** full algebraic **circuits** over `S_3` are `NP`-complete (`Csat(S_3)`) / not in `RP` under rETH+CDH (`CEqv(S_3)`).
- **`(S_3, ·, [, ])` & `(D_{2p}, ·, [, ])` (`Kompatscher 2019`, `arXiv:1808.07776` Question 10):** explicitly **left open** in `1808.07776` and **unsolved** in all `20/20` `S2` citers and `9/9` full-text scanned papers below. Thus `Id(S_3, ·, [, ]) ∈ coRP` and `Eq(S_3, ·, [, ]) ∈ RP` sits strictly between `PolSat`/`PolEqv` and `Csat`/`CEqv` (assuming `NP ≠ RP`).

---

## 4. Mandatory Registries (`12/12`) + `FMS 148` + `WATCHLIST`

| # | Registry / Source | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `dmtcs\.536\|hal-00990480\|Horváth.*Szabó\|Horvath.*Szabo\|Kompatscher\|MOD3-AFFINE\|1808\.07776\|2501\.12260` | `1` line / `1/813` files (`1.81s`, unrelated `1337` directed hypergraph issue) |
| 2 | `isitsolved.com` live (`tools/isitsolved_watch.py query --no-fail`) | `"dmtcs.536"`, `"Horvath Szabo"`, `"Kompatscher"`, `"S_3 commutator"` | `0 / 0 / 1` (`IIS-C-2072` `2602.04034v1`, unrelated) `/ 17` (unrelated `SL_3(8)` / `PSL_3(8)` / `MO 35701`) |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_169.xml`, `200` items) | `dmtcs.536`, `horvath`, `horváth`, `kompatscher`, `kawalek`, `kawałek`, `krzaczkowski`, `s_3`, `dihedral`, `commutator` | `0` relevant hits (`2` unrelated) |
| 4 | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | same keywords | `0` hits |
| 5 | `WATCHLIST.md` (`watch/WATCHLIST.md`) | same keywords | `0` relevant hits (`8` unrelated dihedral/commutator/Horváth-Kania repos) |
| 6 | `mathdiscoveries.org/sitemap.xml` (`548` URLs) | `horvath`, `szabo`, `kompatscher`, `dmtcs-536`, `dmtcs536`, `commutator`, `dihedral` | `HTTP 200`: `0` hits |
| 7 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"dmtcs.536"`, `"extended equivalence and equation solvability"`, `"S_3" "commutator" "solvability"` | `HTTP 200`: `1` (self `hal-00990480`) `/ 1` (self) `/ 0` |
| 8 | `Zenodo` (`zenodo.org/api/records`) | `"dmtcs.536"`, `"00990480"`, `"1808.07776"` | `HTTP 200`: `0 / 0 / 0` |
| 9 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.46298/dmtcs.536`, `extended equivalence and equation solvability problems for groups`, `S3 commutator equivalence solvability` | `HTTP 200`: `5` (unrelated seals/covid/ishihara) `/ 0 / 0` |
| 10 | `DataCite` (`curl -g`, `api.datacite.org/dois`) | `"10.46298/dmtcs.536"`, `"hal-00990480"`, `"1808.07776"`, `"extended equivalence" AND "groups"` | `HTTP 200`: `2` (`STACS.2024.45`, `STACS.2023.4` — both scanned clean below!) `/ 0 / 0 / 5` (PDE symmetry analysis, unrelated) |
| 11 | `HexagonMath` (`hexagonmath.org/api/v1/works`) | `dmtcs.536`, `Horvath Szabo`, `Kompatscher`, `S_3 commutator` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 12 | `LeftToSolve` (`/api/search?q=`) | `dmtcs.536`, `Horvath Szabo`, `Kompatscher` | `HTTP 200`: `1 / 6 / 0` |
| 13 | `GitHub Issues/PRs` (`api.github.com/search/issues`) | `"dmtcs.536" OR "hal-00990480" OR "1808.07776"` | `HTTP 200`: `1` (`facebookresearch/atlas-lean#38225`, closed PR verifying basic solvable-group textbook criteria — unrelated) |
| 14 | `arXiv API` (`export.arxiv.org/api/query`) | `au:Kompatscher AND ...`, `au:Horvath AND ...`, `(au:Kawalek OR au:Krzaczkowski) AND all:group`, `all:"affine subspace" AND all:"mod 3" AND all:zero` | `HTTP 200`: `8` (all checked; `1808.07776`, `2105.00689`, `STACS.2024.45` scanned) `/ 86` (top 10 physics/unrelated) `/ 7` (`2501.12260`, `2010.11788`, `1710.08163` scanned) `/ 0` |

---

## 5. Full-Text `PDFKit` Scans (`9` Distinct Non-VoR OA PDFs)

All files verified `%PDF-` header, first-page title, and extracted via Swift `PDFKit`.

| File | Work / Relationship | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Hits / Finding |
|---|---|---:|---:|---:|---:|---|---|
| `arx_1808_07776.pdf` | Kompatscher (*Acta Math. Hungar.* 2019), *Notes on extended eq. solvability & identity checking* | `8` | `152,236` | `27,155` | `26,569` | `3d6e27cbbda6172e9c3940f1f5f6bcf2efb5d7928247279f1586997f6b7e5246` | Explicitly leaves Question 10 (`D_{2p}, S_3` with `[, ]`) open; `coRP=0, RP=0, Valiant=0` |
| `arx_2010_11788.pdf` | IKKW22a (*ToCS* 2022/24), *Equation satisfiability in solvable groups* | `18` | `252,358` | `45,259` | `43,865` | `cfab2a5e49cc1b323ce924b28224345eae443661542268357419400baeae46bb` | Cites HS11; `PolSat`/`PolEqv` only, `coRP=0` |
| `arx_2105_00689.pdf` | Kompatscher (2023), *CSAT and CEQV for nilpotent Maltsev algebras of Fitting length > 2* | `23` | `321,080` | `77,600` | `75,268` | `a960b8705b7fc61a2f69865ad29a7d3d8f3063c4698f6f9867aeac1c1a3032b3` | Nilpotent algebras only; `S_3=0, dihedral=0` |
| `arx_2501_12260.pdf` | Idziak–Kawałek–Krzaczkowski (*ICALP 2025*), *Nonuniform DFAs over finite algebraic structures* | `26` | `627,368` | `100,159` | `96,489` | `42c79eb32c68c48fe5ffa679d14ec31ea5b00e74128544da9fe2cec26ec81f8d` | `PolEqv`/`ProgSat` + `CEqv` (requires nilpotence); `coRP=0, S_3=0, dihedral=0` |
| `icalp22_127.pdf` | IKKW22b (*ICALP 2022*), *Satisfiability Problems for Finite Groups* | `20` | `937,292` | `70,523` | `68,431` | `ee43f094c6243ba3d1c67880ee64ca3943d956dd0785824271c391c8ab89f0b0` | `PolSat(D_m) ∈ RP` (`·`-only, NO `[, ]`); `HS11=0, coRP=0, Valiant=0` |
| `arx_1710_08163.pdf` | Idziak–Krzaczkowski (*LICS 2018*), *Satisfiability in multi-valued circuits* | `50` | `567,648` | `122,171` | `118,626` | `37df6b97ccf4f5b6e3b4f2ee87b025beba1de82844989878d69a1b2f43767774` | Confirms `Csat(S_3)` NP-complete vs `PolSat(S_3)` in P; `coRP=0, Valiant=0` |
| `arx_2002_10145.pdf` | Weiß (*ICALP 2020*), *Hardness of equations over finite solvable groups under ETH* | `19` | `722,470` | `62,904` | `60,955` | `d40513d02fab1ade5dd5d1312d809f93da8f201abdd14d063430931062af91d3` | Cites HS11; `PolSat` ETH hardness only; `coRP=0` |
| `stacs23_4.pdf` | Aichinger (*STACS 2023*), *Checking Quasi-Identities over Finite Mal'cev Algebras* | `12` | `800,359` | `37,476` | `36,284` | `029dab3440d537110bfd9cc60c79b81f769d993d6b05c06b334922db8085c259` | Cites `dmtcs.536`; quasi-identities only (`coRP=1` biblio) |
| `stacs24_45.pdf` | Kawałek–Kompatscher–Krzaczkowski (*STACS 2024*), *Circuit Equivalence in 2-Nilpotent Algebras* | `17` | `950,699` | `53,058` | `51,792` | `3b94d085ae8706c1dfd37287000531ac64d0d7a1c6817cb3fba1a88f84b78de6` | Cites `dmtcs.536`; 2-nilpotent algebras only; `coRP=0, S_3=0` |
| **Non-VoR Total (G2)** | **`9` PDFs / `9` distinct works** | **`193`** | **`5,331,510`** | **`596,305`** | **`578,279`** | — | **Clean** |

---

## 6. `search_web` Queries (`6` Executed) & Disclosed Residuals

- `6` web queries: `Horváth Szabó dmtcs.536 / S_3 commutator coRP/RP/BPP`; `Kompatscher 1808.07776 dihedral`; `2501.12260 IKKW S_3`; `affine subspace indicator mod 3 Valiant-Vazirani coRP`; `Földvári Horváth commutator`; `Notes on extended equation solvability 1808.07776` — zero prior resolutions.
- **Disclosed residuals (for G3):** `OpenAlex` (daily `429`), `S2` on `ARXIV:1808.07776` (`429`, stopped after `dmtcs.536` `20/20`), `zbMATH` `foldvari` (`404`), `Rossi–Aichinger ISMVL 2024` (closed access), `Földvári–Horváth IJAC 2020` (no OA PDF fetched), `Kompatscher LMCS 2022` (`1911.01479`) & `2002.08634` & `2106.02947` & `2311.17440` (not downloaded; `1808.07776`/`2010.11788`/`2105.00689`/`2501.12260`/`ICALP22`/`STACS23`/`STACS24`/`LICS18`/`ICALP20` already scanned), `DBLP` (Anubis PoW), `ECCC`, `MathSciNet`, `Google Scholar`, `au:Horvath` arXiv tail (`11–86`).
