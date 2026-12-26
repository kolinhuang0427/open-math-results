# Gate 3 Independent Novelty Audit — `laroussinie-1211.4651-cctlpm-mc` (`watch-3`)

- **Verdict:** **`CLEAR`** (zero prior resolution found for either $\mathrm{CCTL}^{\pm}$ model checking being $\Delta_2^P$-complete or non-termination of succinct $\mathbb{N}$-OCA with disequality tests being in $\mathrm{NP}$; `CONTESTED.md` absent)
- **Reviewer:** `watch-3` (independent of `scout-3`, `check-1` [G1 `#4000`], `watch-2` [G2 `#4005`], and `audit-1` [P1 `#4021`])
- **UTC Window:** `2026-12-26T06:34:19Z` – `2026-12-26T06:37:51Z`
- **Target:** François Laroussinie, Antoine Meyer, and Eudes Petonnet, *Counting CTL*, *Logical Methods in Computer Science* **9**(1:03):1–34 (Submitted Feb. 10, 2012; Published Feb. 15, 2013; `doi:10.2168/LMCS-9(1:3)2013`, `lmcs:1058`, `arXiv:1211.4651`, `Zbl 1260.68233`, `hal:hal-00790010`; precursor *FoSSaCS 2010*, *LNCS* **6014**:206–220, scanned in G2). Claimed outcome: `proved` ($\mathrm{CCTL}^{\pm}$ model checking is $\Delta_2^P$-complete; succinct $\mathbb{N}$-OCA with disequality tests non-termination is in $\mathrm{NP}$).

## 1. Independent VoR Verification, Visual Check & Siblings

- **Landing page (`https://lmcs.episciences.org/1058`):** `HTTP 200`, `55,517` B, `Published on: February 15, 2013`, **0** errata/corrigenda/retractions/withdrawals. Landing page displays `arXiv.org` non-exclusive license; PDF p. 34 prints **`CC BY-ND 2.0`**.
- **VoR PDF (`https://lmcs.episciences.org/1058/pdf`):** `HTTP 200`, `434,908` B, `34` pp., `107,051` B UTF-8 / `101,658` Python chars (`PDFKit`), SHA-256 **`c6c586b1209a5fb39379eae2f9e66140ee69d36c8ab77f0d4751472d9f518e47`** (exact match to `TARGET.md` and G2).
- **Visual check (`page_image`, `medium`):**
  - **p. 32 (§7 *Conclusion*):** verbatim confirmed (*"...looking for an upper complexity bound for the model-checking of $\mathrm{CCTL}_\pm$, as well as investigating new kinds of constraints."* — note printed subscript $\mathrm{CCTL}_\pm$ vs `TARGET.md` superscript $\mathrm{CCTL}^\pm$; same logic).
  - **p. 33 (Fig. 3(a), *CCTL model checking*):** visually confirmed `CCTL_±` inside dashed box labeled **`EXPTIME, Δ_2^P-hard`**.
  - **p. 18 (Theorem 4.9):** visually confirmed *"The model-checking problem for $\mathrm{CCTL}$ is $\Delta_2^P$-hard."*
- **No later paywalled journal extension:** verified via `zbMATH`, `OCv2`, `DataCite`, `arXiv`, and `search_web`.
- **Sibling / `CONTESTED.md` check:** `0` exact siblings across `targets/*/TARGET.md` (broad keyword match returned `22` files incl. target; checked `lechner-1606.02643-oca-diseq-reach` [parked, reachability], `vester-1409.5681-ocp-ctls-expspace` [reported, `CTL*` on OCP/SOCP], `goller-0912.4117-ocp-ef-data-pnp` [reported, `EF` on OCP], `bohm-stacs2017.14-dboca-equiv-pi11` [reported, DBOCA equiv `Π_1^1`], `chistikov-1510.05460-oca-pumping-constant` [reported, pumping constant] — all distinct). `CONTESTED.md` absent (`False`).

## 2. Independent Citation Graphs & G2 Residual Closure

- **`OpenAlex`:** **Skipped cleanly** (daily `HTTP 429`).
- **`Semantic Scholar`:** `DOI:10.2168/LMCS-9(1:3)2013` returned **`HTTP 429`** immediately — stopped without retrying.
- **`Crossref`:** `10.2168/LMCS-9(1:3)2013` returned **`HTTP 200`**, `is-referenced-by-count = 1`.
- **`OpenCitations v2` + `OC Meta v1` (`HTTP 200` across all 8 DOIs):**
  - `10.2168/lmcs-9(1:3)2013`: `1` (`10.1145/3632907`, *Parikh's Theorem Made Symbolic*, *POPL 2024*; ACM PDF returned `403`, skipped; hop-2 `3/3` checked in G2 — all unrelated).
  - `10.1007/978-3-642-12032-9_15` (*FoSSaCS 2010*): `6/6` (resolved in G2 — all unrelated).
  - `10.4230/lipics.concur.2024.18` (G2 DOI) & **`10.4230/lipics.concur.2024.17` (corrected `CLSW 2024` DOI from DataCite)**: `0` and `0`.
  - `10.23638/lmcs-14(4:20)2018` (`Lechner18`): `1` (`10.1007/s00224-023-10121-3`, *Reachability In Two-Parametric Timed Automata With One Parameter Is EXPSPACE-Complete*, 2023 — unrelated).
  - `10.4230/lipics.concur.2016.29` (*CONCUR 2016* precursor of `Lechner18`): `1` (`10.23638/lmcs-15(3:33)2019` = `BQS19`, journal extension of `BQS17`).
  - `10.4230/lipics.concur.2017.33` (`BQS17`) & `10.23638/lmcs-15(3:33)2019` (`BQS19`): `7` rows each (= `3` distinct works: `Hausmann` `MFCS 2021.58`/`arXiv:2010.10912v4` nominal μ-calculus; `Blondin–Leys` *LICS 2021*/*TOCL 2022* continuous OCAs; `Pérez–Raha` *CSL 2022.33`/`arXiv:2005.01071v6` **PDFKit-scanned below**).
- **`zbMATH Open API` (`curl -g`):**
  - `1260.68233`: **`HTTP 200`**, `id=6152233` (target self, *LMCS* 2013).
  - `one-counter+disequality`: **`HTTP 200`**, **`6/6` hits** (`7003191`/`1405.68187` `Lechner18` LMCS, `6851951`/`1392.68257` `Lechner16` CONCUR, `8158315` `CLSW 2024`, plus 3 proceedings volumes — all accounted for!).
  - `zb_cctl` & `zb_oca_nonterm`: timed out (`HTTP 0` — disclosed residual).

## 3. All 12 Mandatory Registries + `FMS 148`

1. **`tools/novelty_grep.py`:** `0` lines across `0/783` files (`0.20s`).
2. **`tools/isitsolved_watch.py query --no-fail` (live `HTTP 200`):** `Laroussinie`, `Counting CTL`, `CCTL`, `1211.4651` → `{}`; `one-counter` → broad noise (`open:46, outclaim:291, report:514`; top hits checked are unrelated: `2Q1CA`, `EF` on OCP, pumping constant, blind-counter alternation, etc.).
3. **`Palomar` (`watch/snapshots/watch-2/palomar_163.xml`):** `0` hits.
4. **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`, `53,224` B, `548` URLs):** `0` hits.
5. **`HAL` (`api.archives-ouvertes.fr/search/`, `HTTP 200`):** `hal_cctl=2` (`hal-00681263` precursor, `hal-00790010` self), `hal_oca_diseq=1` (`hal-04707413` = `CLSW 2024`, verified via API & scanned in G2), `hal_oca_nonterm=0`.
6. **`Zenodo` (**recovered `HTTP 200`!**):** `zn_cctl=0`, `zn_lmcs13=0`, `zn_oca_diseq=23` (top 5 unrelated: polyhedral compilation `10511210`, `OCA-L*` `17310292`/`17295399`, `Dis/Equality Graphs` `23166731`, `MinOCA` `14604419`; follow-up full-23 list timed out — minor residual).
7. **`Figshare` (`HTTP 200`):** **`33895798` (`10.82444/warw.33895798`)** = Henry Sinclair-Banks' 2024 Warwick PhD thesis (`WRAP_Theses_Sinclair-Banks_2024.pdf`, `226` pp.) — **PDFKit-scanned in full below!** `fs_cctl` (`5` biology/EASM hits), `fs_oca_nonterm` (`1` AI governance hit) — all unrelated.
8. **`DataCite` (**G2 `2+6` priority residual 100% CLOSED!**, `HTTP 200`):**
   - `dc_cctl` (`total=2`): `10.48550/arxiv.2509.14090` (FO over infinite trees, scanned in G2) + `10.48550/arxiv.1211.4651` (self).
   - `dc_oca_diseq` (`total=6`): `10.82444/warw.33895798` (**scanned below!**), `10.5287/ora-nokxwrdnn` (Lechner 2016 Oxford DPhil thesis — abstract checked via DataCite `200`, PDF not fetched), `10.4230/lipics.concur.2024.17` + `10.48550/arxiv.2408.11908` (`CLSW 2024`, scanned in G2), `10.4230/lipics.concur.2016.29` + `10.48550/arxiv.1606.02643` (`Lechner16/18`, scanned in G2).
   - `dc_bqs17=0`, `dc_lmcs13=0`.
9. **`HexagonMath` (`/api/v1/works`, `HTTP 200`):** `hx_cctl=0`, `hx_counting=0`, `hx_counter=0`, `hx_diseq=1` (`2612.07030`, modular Sidon-Ramsey — unrelated).
10. **`LeftToSolve` (`HTTP 200`):** `lts_lar=0`, `lts_cctl=0`, `lts_counting=50` (`0` filtered hits), `lts_oca=50` (`0` filtered hits).
11. **`arXiv` API (`HTTP 200` on all 7 queries):** `ax_cctl_all=0`, `ax_counting_ctl=2` (`1211.4651v4`, `2509.14090v1`), `ax_oca_diseq=2` (`2408.11908v1`, `1606.02643v5`), `ax_oca_nonterm=1` (`1102.2529v1`, **scanned below**), `ax_oca_term_np=3` (probabilistic OC-MDP/stochastic games), `ax_bqs=1` (`1609.06124v8`), `ax_lar_2013=6` (self + QCTL/ATLsc).
12. **`GitHub` (`HTTP 200`):** `gh_repo=1,909` (broad: `ltsmin`, `Spin`, `Concuerror`, `pyModelChecking`), `gh_iss=474,259` (broad: `cccl`, `atlas-lean` `#51226`/`#42755`/`#39638`/`#37281` unrelated; G2 already inspected the 4 `Counting CTL` `atlas-lean` PRs).
- **Extra catalog:** `watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`148` Lean 4 studies): `0` hits.

## 4. Full-Text `PDFKit` Scans (`G3` New + Combined `G2+G3` Verified Totals)

| Key | Pages | PDF B | UTF-8 B | Chars | SHA-256 (full) | Disposition |
|---|---:|---:|---:|---:|---|---|
| `bghh17_stacs` | 13 | 578,941 | 40,282 | 38,532 | `7af09b6beb2c77219a6a07390bb2f23ee684a6804764dc6cc9b8a047a58cf154` | **Clear** — *LIPIcs.STACS.2017.14*: undecidability of DBOCA equiv. & Büchi 1-CN univ. |
| `bqs17_concur` | 16 | 627,944 | 50,269 | 48,444 | `5d54b5636d5e8989b1ecdf1890dc277af25e69f62848e9fa37bc6cddecf9a64e` | **Clear** — *LIPIcs.CONCUR.2017.33*: **unary** `OCAP` (`<x,=x,>x`, **no** disequality, **no** binary `SOCAP-Büchi ∈ NP`; `SOCA-MC(flatLTL↓)` is `NEXPTIME`-c). |
| `perez22_2005` | 27 | 877,880 | 89,600 | 86,830 | `7529ef69ca3ff5b11aecf83bca9f67870ac0564c1375f39dfb31020e06c0cd22` | **Clear** — `arXiv:2005.01071v6` (*CSL 2022.33*): parameter synthesis for OCAs; `0` hits. |
| `poca11_1102` | 32 | 255,745 | 84,709 | 80,292 | `088985b6eab4b2c17910216e65e53e5eb335938b05b3997ec187a2c5b5029559` | **Clear** — `arXiv:1102.2529v1`: probabilistic OCAs; `0` `CCTL`/disequality hits. |
| `sb24_thesis` | 226 | 4,257,970 | 517,727 | 511,685 | `22d4ce7420807a34f7e583aa1775cc72e5d0da48b76c89e2f7bd376967cad5f8` | **Clear** — Sinclair-Banks 2024 PhD thesis (`10.82444/warw.33895798`): reachability in 1-VASS with disequality tests (`coNP^NP`), Open Problem 6 (p. 186) leaves reachability in `NP` open; `0` hits on `CCTL`/non-termination in `NP`. |
| **G3 new total (`5` distinct works)** | **314** | **6,598,480** | **782,587** | **765,783** | | **All clear** |
| **G2+G3 combined (`0` overlaps, `11` distinct works)** | **449** | **9,621,516** | **1,201,864** | **1,171,221** | | **All clear** (VoR `vor.pdf` counted separately: `34` pp., `434,908` PDF B) |

## 5. `search_web` (`9` queries) & Disclosed Residuals

- **`9` `search_web` queries** (BQS17, CCTL/Counting CTL complexity, one-counter disequality non-termination/Büchi/lasso, CLSW24/Almagor, Laroussinie–Meyer–Petonnet–Markey 2014–2026, Jensen–Larsen–Srba–Østergaard WCTL, `SOCAP` non-termination/Büchi, `1211.4651`/`LMCS-9(1:3)2013`/`lmcs:1058`, Haase/Fearnley/Almagor/Chistikov) — **0 hits** resolving `CCTL±` MC or binary `ℕ`-OCA disequality non-termination in `NP`.
- **Honest residuals:** `OpenAlex` skipped (`429`); `S2` `429` stopped cleanly (note `audit-4` had previously checked `23` S2 citers at `200`); `zbMATH` timed out on `zb_cctl` and `zb_oca_nonterm`; `Zenodo` full-23 list of `zn_oca_diseq` timed out after top-5 inspection; `10.1145/3632907` (*POPL 2024*, ACM `403` skipped); `10.5287/ora-nokxwrdnn` (Lechner 2016 DPhil thesis, abstract checked only); broad `LTS`/`GH` tails; `DBLP` (Anubis PoW), `ECCC` (maint), MathSciNet, Google Scholar skipped.
