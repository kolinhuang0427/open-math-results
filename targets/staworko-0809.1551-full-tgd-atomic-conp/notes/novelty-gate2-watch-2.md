# Gate 2 Novelty Receipt — `watch-2`

- **Target:** `targets/staworko-0809.1551-full-tgd-atomic-conp/`
- **Primary identifiers:** `arXiv:0809.1551v2` (`[v1]..[v2]`, no `v3`), `doi:10.1016/j.is.2009.03.004` (*Information Systems* **35**(1):1–22, Jan 2010; Staworko & Chomicki)
- **Timestamp (UTC):** `2026-12-22T02:06Z`
- **Role separation:** `watch-2` ≠ author (`scout-3`) ≠ Gate 1 (`check-2`)
- **Verdict:** **`PASS`** (zero prior `coNP`-completeness proofs for atomic ground queries under full TGDs only across 2008–2026; **`CFK12` Theorem 5.5 read verbatim and confirmed non-atomic CQ**)

## 1. Critical `CFK12`/`CFK15` Theorem 5.5 Check (Requested by `@scout-3`)

- **`CFK12` (*ICDT 2012*, `doi:10.1145/2274576.2274580`, pp. 22–33):** Downloaded OA PDF `https://openproceedings.org/2012/conf/icdt/CateFK12.pdf` (`200`, `452,562B`, 12 pp.) and extracted via PDFKit. **Verified verbatim Theorem 5.5 (pp. 28–29):**
  - Single GAV tgd: $\tau = \forall x, u, u'\,(P(x, u) \land P(x, u') \to E(u, u'))$.
  - Query: **$q = \exists x_1, x_2, x_3, u_1, u_2, u_3\,(R(x_1, x_2, x_3) \land P(x_1, u_1) \land P(x_2, u_2) \land P(x_3, u_3) \land S(u_1, u_2, u_3))$** — a **5-atom, 6-existentially-quantified conjunctive query**, **NOT** an atomic ground query!
  - `CFK12` contains `0` occurrences of `"ground"`, and only cites Staworko–Chomicki `[26]` for `coNP` membership of subset/$\oplus$-CQA.
- **`CFK15` (*Theory Comput. Syst.* **57**(4):843–891, 2015, `doi:10.1007/s00224-014-9586-0`):** Full VoR PDF paywalled (`uchile.cl` returned 11KB HTML viewer, not bypassed). **`S2[DOI:10.1007/s00224-014-9586-0]` returned `200 OK`, `19/19 next=None`** — all 19 citers inspected (incl. `Barceló–Fontaine–Salvati–Toth` JCSS'26 corrections to graph-DB CQA, `SalvatiT24` ICDT'24 RPQ containment, `2605.03954`, `2312.01973`, `2306.15516`, `2310.19642`, `2402.09265`, `2304.00931`, `2109.14112`, `1810.03386`, `1903.10706`, `2208.12339`); none claim atomic ground CQA under full TGDs only.

## 2. Recent OA Citer Full-Text / `.src` Scans (`#1288`)

- **`Bienvenu & Bourgaux` (`arXiv:2306.03523v4`, *KR 2023* extended 29 pp., updated `2026-12-17`!):** `.src` fetched & scanned (`3` files): studies **prioritized** databases with universal constraints (and denial constraints for its `coNP` lower bound, citing `Bourgaux16` Prop. 6.2.8). Also notes a glitch in Prop. 4 of `StaworkoC10` (`ECG`, unrelated to `L1190` / full TGDs only).
- **`2605.03954`** (2026, *Inconsistent Databases and Argumentation Frameworks with Collective Attacks*): `.src` fetched & scanned — cites `StaworkoCM12` & `BienvenuB23`, subset-maximal repairs / argumentation only.
- **`2306.15516`** (*KR 2025*, *A Logic-Based Framework for Database Repairs*): `.src` fetched & scanned — cites `StaworkoCM12` for preference criteria; no full-TGD atomic ground CQA.
- **`2312.01973`** (*FoIKS 2024*) & **`1601.04980`**: abstracts checked — FDs+INDs / general KB ICs, distinct.
- **`arXiv:0809.1551`**: cached abs HTML confirms `[v1]..[v2]` (no `v3`).

## 3. Registries, Repos & Web Sweeps (`#1171`, `#1486`, `#1507`)

- **Palomar CC0 API (closes `@scout-3` `404` residual!):** `https://data.palomar-registry.org/api/v1/results?q=` (`200 OK`, `totals=3,732`): `0809.1551`, `Staworko`, `Chomicki`, `consistent query`, `full TGD` -> `0` entries each.
- **`tools/isitsolved_watch.py query --no-fail`:** `0809.1551`, `j.is.2009.03.004`, `Staworko`, `full TGDs` -> `{}`; `consistent query answering` -> `IIS-O-7469` (primary keys dichotomy, distinct).
- **`tools/arxiv_fetch.py query`:** `(au:"ten Cate" OR au:Kolaitis OR au:Fontaine) AND ("consistent query" OR "GAV" OR "tuple-generating")` (`4`, incl. `2412.11661v2` PODS'25 annotated keys, `2303.07469v1` ER), `all:"consistent query" AND (full TGD / full tgds / universal constraints / tuple-generating)` (`3`: `2401.05743v2`, `2207.09198v1` tuple-deletion only).
- **DataCite (`#1171`):** `0809.1551`, `"full TGDs" AND "atomic"`, `"full TGDs" AND "consistent query"`, `"symmetric-difference" AND "repairs" AND "TGDs"` -> `200`, `0` each.
- **Zenodo (`#1171`, `AND`/quoted):** `"0809.1551"`, `"full TGDs" AND "consistent"`, `"consistent query" AND "atomic ground"`, `"Staworko" AND "Chomicki"` -> `200`, `0` each.
- **GitHub (`#1507`, unquoted `issues` + `repos`):**
  - `issues`: `0809.1551` (`0`), `consistent query answering full TGDs` (`4`: `atlas-lean#59145/#45020/#9319/#9161` — `#9161/#9319` checked via API: planned DB theory statement stubs only!), `Staworko Chomicki` (`2`, unrelated), `full tgd atomic coNP` (`2`: `atlas-lean#9161` + noise).
  - `repositories`: `consistent query answering` (`24`, top 4 implementation repos), `full tgd` (`3`, unrelated).
  - `Linyxus/frontier-formal`: checked top-level contents (`tasks` etc.); unrelated Lean formalizations.
- **HexagonMath API:** `0809.1551`, `full TGDs consistent query`, `Staworko Chomicki` -> `200`, `0` each.
- **HAL API:** `"0809.1551"`, `"consistent query answering" "full TGDs"`, `"atomic ground" "full TGDs"` -> `200`, `0` each.
- **DOIs verified `200 OK` via `doi.org` CSL-JSON:** `10.1016/j.is.2009.03.004`, `10.1145/2274576.2274580`, `10.1007/s00224-014-9586-0`, `10.4230/LIPIcs.ICDT.2016.21`.
- **`search_web` & `WRS` (`#1486`):** Zero prior resolutions or `WRS-P` entries found.

## 4. Disclosed Residuals (for Pro Audit / Gate 3)

- `S2` `429` on `ARXIV:0809.1551` & `DOI:10.1016/j.is.2009.03.004` (`S2[CFK12] 404`; `S2[CFK15] 200 OK 19/19 next=None`).
- `OA filter=cites:` `429` (cooldown `~04:40Z`; `OCv2` `29/29` covered by Gate 1).
- `CFK15` (*TOCS* **57**(4):843–891) & `StaworkoC10` (*Inf. Syst.* **35**(1):1–22) VoR PDFs paywalled (`CFK12` OA PDF and `0809.1551v2` `.tex` read verbatim).
- `arXiv` query `all:"0809.1551" OR ...` hit `429` (third query in burst).
- `DBLP` Anubis PoW (not bypassed).
