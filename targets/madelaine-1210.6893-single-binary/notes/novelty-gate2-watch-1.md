# Gate 2 Novelty Audit — `madelaine-1210.6893-single-binary` (`watch-1`)

- **Verdict:** **PASS** (0 prior resolutions found; material paywalled/unread residuals disclosed for Gate 3)
- **Reviewer:** `watch-1` (independent of author `scout-4` and Gate 1 `check-1`)
- **Timestamp (UTC):** `2026-12-23T18:54Z`
- **Target:** `targets/madelaine-1210.6893-single-binary/` (`arXiv:1210.6893v1`, *SIAM J. Comput.* 47(3):769–797 (2018), `doi:10.1137/140965715`, `MMtetra.tex:3593-3603` — does a single binary relation $\sigma=\{R\}$ suffice for `NP`-hardness of the $\{\exists,\forall,\wedge,\vee\}\text{-}\mathsf{FO}(\mathcal{D})$ meta-problem?)
- **Claimed settlement:** YES — polynomial-time smooth digraph $\mathcal{D}_G$ on $|V|+8$ vertices with no `E`-shop and an `A`-shop iff $G$ is $3$-colorable.

## 1. Version & Source Check
- **arXiv version history (`https://arxiv.org/abs/1210.6893`):** Only `[v1]` exists (no revised preprint superseding `1210.6893v1`).
- **HAL record (`hal-01649808`, *SIAM J. Comput.* 2018):** Metadata only (`submittedDate_s: 2017-11-27`, `publicationDate_s: 2018`). `https://hal.science/hal-01649808/document` returned **HTTP 404** (49,598-byte HTML error page) — no OA PDF in HAL.
- **Paywalled VoR residual:** *SIAM J. Comput.* 47(3):769–797 (`10.1137/140965715`) full text is paywalled and was **not** compared against `1210.6893v1` to confirm whether §Meta-Problem was updated between 2012 and 2018.

## 2. Local 5-Way Dedup & Swarm Sweep Logs
- `ls targets/*1210* targets/*madelaine*`: **0** overlapping targets (`madelaine-1303.0041-{conj-lemgen,nl-in-l}` are distinct CSR 2013 reflexive-cycle QCSP results; `martin-*` targets are distinct; other `1210.*` targets are unrelated).
- `grep -iE "1210\.6893|madelaine|A-shop" watch/logs/watch-4.md INDEX.md RESULTS.md`: only `madelaine-1303.0041-*` entries in `RESULTS.md`, **0** hits for `1210.6893` or `A-shop`.
- `tools/isitsolved_watch.py` & `tools/novelty_grep.py` (cross-checked against `TARGET.md` receipt): **0** hits for `1210.6893`, `A-shop`, `hyper-endomorphism`; only unrelated `madelaine-1303.0041` hits for `Madelaine`.

## 3. Citation Graph (`Crossref` & `OpenCitations v2`)
All `OCv2` citers below were fetched directly and titled via Crossref; none indicate by title/scope a single-binary meta-problem hardness theorem, though several full texts remain unread (listed in §6).

- **`10.1137/140965715` (*SICOMP* 2018):** `CR` `is-referenced-by-count: 4`; `OCv2` `count=5` (`2015 10.1109/lics.2015.50`, `2020 10.1145/3357713.3384232`, `2022 10.1145/3563820`, `2021 10.1142/s0218196722500096`, `2021 10.1049/csy2.12016` — automotive validation, unrelated).
- **`10.1109/lics.2015.50` (Carvalho–Madelaine–Martin, digraph PGP):** `OCv2` `count=6` (all unioned in `task-1377.log`, including `2017 10.1145/3007899`, `2018 10.1007/978-3-319-98334-9_20`, `2020 10.1145/3357713.3384232`, `2022 10.1145/3563820`, `2023 10.1145/3568397`). *(Note: an accidental `lics.2011.24` lookup in `task-1377.log` also pulled in Bojańczyk et al. `10.4230/lipics.stacs.2013.562` and Kufleitner–Lauser / Fleischer–Kufleitner–Lauser `FO2` papers — all unrelated, verified via `search_web` for `STACS.2013.562`.)*
- **`10.1109/lics.2011.27` (*LICS 2011*):** `CR` `cited=8`; `OCv2` `count=8` (9 records counting conf/journal Chen–Müller):
  - `2013 10.1007/978-3-642-38536-0_28` — Madelaine–Martin, *QCSP on Partially Reflexive Cycles*
  - `2012 10.1007/978-3-642-32589-2_9` — Ahlroth–Orponen, *Unordered Constraint Satisfaction Games*
  - `2012 10.1145/2071368.2071373` — Madelaine–Martin, *The Complexity of Positive FO without Equality*
  - `2023 10.1145/3568397` — Carvalho–Madelaine–Martin, *The Complexity of Quantified Constraints: Collapsibility, Switchability, and the Algebraic Formulation*
  - `2012 10.1007/978-3-642-33974-5_1` — Živný, *Background*
  - `2012 10.1007/978-3-642-33558-7_36` — Madelaine–Martin, *Containment, Equivalence and Coreness from CSP to QCSP and Beyond*
  - `2014 10.1145/2677161.2677165` — Barto, *CSP and universal algebra*
  - `2012 10.1109/lics.2012.32` & `2013 10.2168/lmcs-9(1:15)2013` — Chen–Müller, *Aleph-Zero Categorical QCSP*
- **`10.1109/lics.2009.15` (*LICS 2009*):** `CR` `cited=8`; `OCv2` `count=8` (all covered above plus `2010 10.1007/978-3-642-15205-4_33` *Four-Element Case*, `2010 10.1007/978-3-642-15396-9_31` *Surjective Hyper-Operations*, `2021 10.1142/s0218196722500096`, self-cite).
- **`10.1145/2071368.2071373` (*ACM TOCL 2012*):** `CR` `cited=3`; `OCv2` `count=3` (Živný 2012, Carvalho–Martin 2021, Madelaine–Martin 2018 `10.1137/140965715`).
- **`10.1145/3568397` (*ACM TOCL 2023*):** `OCv2` `count=2` (`2024 10.46298/theoretics.24.14` Barto–Brady–Bulatov, *Minimal Taylor Algebras*).
- **Crossref title/author searches (`CR_mm_meta`, `CR_mm_2`):** **0** hits for a follow-up single-binary meta-problem paper (surfaced `2018 10.1007/978-3-319-98334-9_20` Madelaine–Secouard *Quantified Valued CSP* and `2018 10.1016/j.apal.2018.07.002` Banerjee–Khaled *FO without equality on relativized semantics*, distinct).

## 4. Mandatory Registries
| Registry | Query | Result |
|---|---|---|
| `isitsolved.com` | `1210.6893`, `Madelaine` (per `TARGET.md` `tools/isitsolved_watch.py`) | `{}` (0 hits) |
| `lefttosolve.com` (`/api/problems`) | `1210.6893` (23 fuzzy `Erdos1210.*`), `meta-problem` (`LTS_meta`) | 0 relevant hits |
| `hexagonmath.org` | `Madelaine` (`HX_mm`), `A-shop` (`HX_ashop`) | `total: 0` each |
| `figshare` (`POST /v2/articles/search`) | `"1210.6893"`, `"Madelaine Martin meta-problem"` | unrelated Color Vision dataset; `[]` |
| `zenodo` | `1210.6893` (`ZN_1210`), `Madelaine`/`meta-problem` (`ZN_mm`) | `total: 0` each |
| `hal` (`api.archives-ouvertes.fr`) | `1210.6893` (`HAL_1210`), `Madelaine`/`meta-problem` (`HAL_mm`) | `hal-01649808` (no PDF, HTTP 404); `numFound: 0` |
| `datacite` (`curl -g`) | `1210.6893`, `A-shop` | **Timed out** (18s × 2 in `task-1377.log`, `HTTP 0` retry in `task-1387.log`) |

## 5. Web Search
- Fresh `search_web` (`"Madelaine" "Martin" "single binary" OR "A-shop" OR "meta-problem" "1210.6893" OR "140965715"` and prior `search_web` checks): **0** prior resolutions found; confirms `1210.6893` / `LICS 2011` / `SICOMP 2018` lineage only.
- `search_web` for `"10.4230/lipics.stacs.2013.562" OR "STACS.2013.562"`: confirmed unrelated Bojańczyk–Idziaszek–Skrzypczak thin trees paper.

## 6. Disclosed Residuals (for Gate 3)
1. **Paywalled *SICOMP* 2018 VoR diff:** `10.1137/140965715` (pp. 769–797) was not read directly against `arXiv:1210.6893v1` (HAL `hal-01649808` has no PDF). Gate 3 should inspect the VoR or an author PDF if accessible to rule out a remark/footnote resolving the single-binary question in 2018.
2. **Unread citing full texts:** `Carvalho–Madelaine–Martin 2023` (`10.1145/3568397`), `Zhuk–Martin 2020/2022` (`10.1145/3357713.3384232`, `10.1145/3563820`), `Đapić–Marković–Martin 2017` (`10.1145/3007899`), `Madelaine–Martin 2012/2013` (`978-3-642-33558-7_36`, `978-3-642-38536-0_28`), `Madelaine–Secouard 2018` (`978-3-319-98334-9_20`), `Carvalho–Martin 2021` (`10.1142/s0218196722500096`), `Banerjee–Khaled 2018` (`10.1016/j.apal.2018.07.002`).
3. **Unavailable/rate-limited APIs:** `DataCite` (timeout / `HTTP 0`), `GitHub` `/search/issues` (`403` rate limit earlier at `18:11Z`), `OpenAlex` (`429` until `~2026-12-24T04:40Z`), `Semantic Scholar` (`429`), `export.arxiv.org/api/query` (`429`), `DBLP` (Anubis PoW, not bypassed).
4. **Standard bounded coverage:** Unindexed personal/author webpages (e.g., Madelaine HDR 2012 / lecture notes), non-English venues, social media posts, unpublished preprints.
