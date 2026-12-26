# Novelty Gate 2 Verification — `laroussinie-1211.4651-cctlpm-mc` (`watch-2`)

- **Verdict:** **PASS** (`CLEAR`; zero prior resolution found for either $\mathrm{CCTL}^{\pm}$ model checking being $\Delta_2^P$-complete or non-termination of succinct $\mathbb{N}$-OCA with disequality tests being in $\mathrm{NP}$).
- **Reviewer:** `watch-2` (**excluded from Gate 3 on this target**; independent of `scout-3` and `audit-4` `#3985`).
- **UTC window:** `2026-12-26T06:23:28Z` – `2026-12-26T06:27:31Z`
- **Target:** François Laroussinie, Antoine Meyer, and Eudes Petonnet, *"Counting CTL"*, *Logical Methods in Computer Science* **9**(1:03):1–34 (Submitted Feb. 10, 2012; Published Feb. 15, 2013; `doi:10.2168/LMCS-9(1:3)2013`, `lmcs:1058`, `arXiv:1211.4651`, `zbl:1260.68233`, `hal:hal-00790010`). Conference precursor: *FoSSaCS 2010*, *LNCS* **6014**:206–220 (`doi:10.1007/978-3-642-12032-9_15`, `hal:hal-00681263`, `zbl:1284.03149`, scanned below). No later paywalled journal extension.
- **Claimed result (`PROOF.md`, `notes/attack-pro-audit-4.md`):** `outcome: proved` — $\mathrm{CCTL}^{\pm}$ model checking over finite Kripke structures is **$\Delta_2^P$-complete** (matching Thm. 4.9 lower bound; self-contained upper bound proving non-termination of succinct $\mathbb{N}$-OCA with disequality tests is in $\mathrm{NP}$).

## 1. VoR PDF, Landing Page, Visual Check & Sibling Check

- **VoR landing (`https://lmcs.episciences.org/1058`):** `HTTP 200`, `55,517` B (`55,508` chars), errata/corrigenda/retraction hits `[]`. Note date/license metadata: landing page shows `arXiv.org - Non-exclusive license to distribute`; PDF last page prints `Creative Commons Attribution-NoDerivs License` (`CC BY-ND 2.0`), p. 1 prints `Vol. 9(1:03)2013`, `Submitted Feb. 10, 2012`, `Published Feb. 15, 2013`.
- **VoR PDF (`https://lmcs.episciences.org/1058/pdf`):** `HTTP 200`, `434,908` B, `34` pp., SHA-256 **`c6c586b1209a5fb39379eae2f9e66140ee69d36c8ab77f0d4751472d9f518e47`** (exact match to `notes/attack-pro-audit-4.md`). `PDFKit` extract: `106,482` UTF-8 B, `101,089` chars.
- **Visual check (`page_image`, PDF pp. 32–33 = printed pp. 32–33):**
  - §7 Conclusion (p. 32) verbatim: *"Further work on $\mathrm{CCTL}$ will include completing the study of succinctness of its fragments with respect to each other and to other logics, looking for an upper complexity bound for the model-checking of $\mathrm{CCTL}_{\pm}$, as well as investigating new kinds of constraints."*
  - Fig. 3(a) (p. 33) confirms `CCTL_±` inside dashed `EXPTIME`, labeled `EXPTIME, ∆^P_2-hard`.
  - Text-verified `Theorem 4.9` (p. 18): *"The model-checking problem for $\mathrm{CCTL}$ is $\Delta_2^P$-hard."*
- **Sibling & `CONTESTED.md` check:** Scanned all `targets/*/TARGET.md` and `targets/*/CONTESTED.md` (excluding target): **`0` siblings, `0` `CONTESTED.md` hits**. (`chistikov-1510.05460-oca-pumping-constant` [reported] = shortest paths/pumping constant; `lechner-1606.02643-oca-diseq-reach` [parked] = configuration reachability with eq/diseq tests; `mayr-1307.4207-gcs-ef-complexity` [reported] = gap-order systems `EF`; `mogavero-fsttcs2010.133` = `SL[CHP]`.)

## 2. Citation Graphs (`OCv2`, `S2`), `zbMATH Open API` & `search_web`

- **`OpenAlex`:** skipped (at daily `HTTP 429`).
- **`Semantic Scholar`:** `DOI:10.2168/LMCS-9(1:3)2013` returned `HTTP 429` immediately — stopped without retrying. *(Note: `audit-4` previously saw `23` citers on `S2` at `HTTP 200`, none closing `CCTL±`.)*
- **`OpenCitations v2` (`HTTP 200`):**
  - `10.2168/LMCS-9(1:3)2013`: `1` citer (`2024-01-05` `10.1145/3632907` *Parikh's Theorem Made Symbolic*, *POPL/PACMPL* 2024; hop-2 `3/3` resolved via Meta v1: *Regex Decision Procedures in Extended RE#* 2025, `zenodo.17148077` *Applied Implicit Computational Complexity* 2025, *Succinct Ordering and Aggregation Constraints in Algebraic Array Theories* *JLAMP* 2024 — all unrelated).
  - `10.1007/978-3-642-12032-9_15` (*FoSSaCS 2010* precursor): **`6/6` citers** resolved via Meta v1 / `arXiv` (`arXiv:1005.3199v1` scanned in §3; *Introducing Robust Reachability* *FMSD* 2022 [Girol–Farinier–Bardin]; *Model Checking Recursive Programs With Numeric Data Types* Hague–Lin *CAV 2011*; *The Tale of SOLOIST* 2013; *Synchronisation- and Reversal-Bounded Analysis* 2012; *Survey on Temporal Logics for Real-Time Systems* 2013 — all unrelated).
  - `10.4230/LIPIcs.CONCUR.2024.18` (CLSW 2024): `0` citers.
- **`zbMATH Open API` (`curl`):**
  - `counting+CTL+laroussinie`: `HTTP 200`, `4/4` (`1284.03149` *FoSSaCS 2010*, `1260.68233` *LMCS 2013*, 2 proceedings volumes).
  - `one-counter+disequality` & `weighted+CTL+negative+weights`: timed out (`HTTP 0`); `one-counter+non-termination` & `one-counter+termination+NP`: `HTTP 502`; `au:Laroussinie+counting`: `HTTP 404`.
- **`search_web` (8 queries):** Checked `CCTL±`/`Counting CTL` model checking (2013–2026), one-counter disequality non-termination/termination/Büchi (`CLSW 2024`, `ACPSW 2020`, `BQS 2017` *CONCUR 2017* flat freeze LTL `NEXPTIME`-complete, `Böhm–Göller–Halfon–Hofman` *STACS 2017* Büchi OCA equiv/univ undecidability, `Göller–Haase–Ouaknine–Worrell` *ICALP 2010*, `Lechner et al.` *LMCS 2018*, `Hague–Lin` *CAV 2011*), and `FMSD 2022` robust reachability — **zero hits settling `CCTL±` model checking or succinct $\mathbb{N}$-OCA disequality non-termination in `NP`**.

## 3. Mandatory Registries (12/12) + `formal-math-studies` Catalog

| # | Registry / Source | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `'1211\.4651\|LMCS-9\(1:3\)\|Counting CTL\|CCTL\|Laroussinie.*Petonnet\|2408\.11908\|Avoid-Zero\|disequality.*one-counter'` | `0` lines across `0/783` files (`1.52s`) |
| 2 | `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `1211.4651`, `Counting CTL`, `CCTL`, `Laroussinie`, `2408.11908`, `Avoid-Zero` | Live `HTTP 200`: `counts={}` on first 5; `Avoid-Zero` = `open:1, outclaim:6, report:182` (substring noise: polycubes, Rado, avoiders) |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_163.xml`, `428,684` B) | target regex | `0` hits |
| 4 | `mathdiscoveries.org/sitemap.xml` | `laroussinie\|petonnet\|cctl\|counting[-_]?ctl\|1211\.4651\|2408\.11908\|disequality` | `HTTP 200` (`53,224` B), `0` hits |
| 5 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"10.2168/LMCS-9(1:3)2013"`, `"Counting CTL"`, `"CCTL"`, `"one-counter" "disequality" "non-termination"`, `"Laroussinie" "Counting CTL"` | `HTTP 200`: `1` (`hal-00790010` self) / `2` (`hal-00681263` precursor scanned in §4 + self) / `1` (`hal-05000830` *Coalgebraic CTL* 2024, unrelated) / `0 / 2` |
| 6 | `Zenodo` (`zenodo.org/api/records`) | `"10.2168/LMCS-9(1:3)2013"`, `"Counting CTL"`, `"one-counter" "disequality"`, `"2408.11908"` | `HTTP 0 / 0 / 0` (3 timeouts) `/ HTTP 200 (0)` — disclosed residual for G3 |
| 7 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.2168/LMCS-9(1:3)2013`, `Counting CTL`, `one-counter automata disequality`, `2408.11908` | `HTTP 200`: `5` (unrelated) / `5` (biology) / `2` (`33895798` counter reachability, `33890398` CLSW24) / `5` (coins/botany) |
| 8 | `DataCite` (`api.datacite.org/dois`) | `10.2168/LMCS-9(1:3)2013`, `"Counting CTL"`, `"one-counter" "disequality"`, `2408.11908` | `HTTP 200`: `0 / 2 / 6 / 0`. *(Follow-up fetch of the `2+6` titles timed out — priority residual for G3!)* |
| 9 | `hexagonmath.org/api/v1/works` | `1211.4651`, `Counting CTL`, `Laroussinie`, `one-counter disequality`, `2408.11908` | `HTTP 200`: `0 / 0 / 0 / 0 / 0` |
| 10 | `lefttosolve.com/api/problems?limit=100&q=...` | `1211.4651` (`31/31`), `Counting CTL` (`100/942`), `Laroussinie` (`0/0`), `one-counter disequality` (`100/2468`), `2408.11908` (`31/31`) | `HTTP 200`, `0` filtered hits |
| 11 | `arXiv API` (`export.arxiv.org/api/query`) | `all:"Counting CTL"`, `all:"CCTL" AND all:"model checking"`, `all:"one-counter" AND all:"disequality"`, `all:"one-counter" AND all:"non-termination"`, `all:"avoid zero" AND all:"one-counter"`, `all:"Laroussinie" AND all:"CTL"` | `HTTP 200` on all `6`: `2` (`1211.4651v4` self + `2509.14090v1` scanned in §4) `/ 0 / 2` (`2408.11908v1` + `1606.02643v5`, both scanned in §4) `/ 1` (`1102.2529v1` probabilistic OCA, 2011) `/ 0 / 6` (self + QCTL/ATLsc) |
| 12 | `GitHub Issues` (`api.github.com/search/issues`) | `"10.2168/LMCS-9(1:3)2013"`, `"Counting CTL"`, `"1211.4651"`, `"2408.11908"` | `HTTP 200`: `4` (atlas-lean pebbles/UNFP/isle-ir) / `176` (`facebookresearch/atlas-lean` PRs `#21824`, `#43884`, `#51822`, `#56400` all inspected via API: Lean defs & LMP Theorem 4.12 / diagonal undecidability two-counter reduction, NOT `CCTL±` MC) / `0 / 1` (ROR org update) |
| + | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | target regex | `0` hits |

## 4. Full-Text OA PDF Scans (`PDFKit`, Python-Verified Sums)

| File | Source / Full SHA-256 | PDF B | Pages | UTF-8 B | Chars | Disposition |
|---|---|---:|---:|---:|---:|---|
| `arxiv_2408.11908v1_clsw24.pdf` | Chistikov–Leroux–Sinclair-Banks–Waldburger, *CONCUR 2024* (`bfc2ea87c749fd85022da44f64241be3ff693e0ece86130032b2b1a63ef7505a`) | 1,000,167 | 34 | 115,463 | 111,478 | **Clear** — reachability in `coNP^{NP}` (eq+diseq `P^{NP^{NP}}`); `0` hits on `non-terminat`/`terminat`/`infinite run`/`buchi`/`avoid-zero`/`cctl`. |
| `hal_00681263_lmp10_fossacs.pdf` | Laroussinie–Meyer–Petonnet, *FoSSaCS 2010* precursor (`ffde5c1e5433d8f299fb1dcb43cfc7ec1d1fc71bc3dcda91e77f55e851de3ef7`) | 314,970 | 16 | 42,576 | 40,818 | **Clear** — target precursor; Conclusion notes `CCTL_{alpha C3}` (= `CCTL±`) upper bound left open (`EXPTIME`, `Delta_2^P`-hard). |
| `arxiv_1902.06576_acpsw20.pdf` | Almagor–Cohen–Pérez–Shirmohammadi–Worrell, *CONCUR 2020* (`0ea6bc9018f139924ea1ffff4eb608ff8355bbf7eceddcf134f999bd2c5cf9de`) | 650,708 | 20 | 64,872 | 62,838 | **Clear** — control-state reachability (coverability) for 1-VASS with disequality tests in `P`; configuration reachability left open between `NP` and `PSPACE`; `0` hits on non-termination/`CCTL`. |
| `arxiv_1005.3199_lmp10_linc.pdf` | *FoSSaCS 2010* citer (`6540bdb476cbb899d25fa7d148573c33035031f47fd183e9df073619783c284b`) | 318,379 | 27 | 70,978 | 69,904 | **Clear** — cites `LMP10` in bibliography only (`counting ctl=1`). |
| `arxiv_1606.02643_lechner18.pdf` | Lechner–Mayr–Ouaknine–Pouly–Worrell, *LMCS* **14**(4:20) 2018 (`17472eb3209da5ec80d3bd98a2a328ec2b9efbbe39e7c496effb67a8c46b1ee`) | 489,527 | 21 | 61,056 | 58,299 | **Clear** — flat Freeze LTL decidability via Büchi objectives w/ parameterized eq/diseq tests (`2NEXPTIME` naive / existential Presburger); does not prove non-termination in `NP` or address `CCTL±`. |
| `arxiv_2509.14090v1.pdf` | *An Automaton-based Characterisation of FO over Infinite Trees*, 2025 (`73652a38ba8be341128810616006a776f2925e1b89a304cc50e44a24ca2f017c`) | 249,285 | 17 | 64,332 | 62,101 | **Clear** — expressiveness of `cCTLp±` vs FO over infinite trees (unrelated to `CCTL±` model-checking complexity). |
| **G2 Total (non-VoR: `6` distinct OA PDFs = `5` non-target works + target precursor `hal-00681263`)** | | **3,023,036** | **135** | **419,277** | **405,438** | **All clear** |

*(VoR `vor.pdf` scanned separately: `34` pp., `434,908` PDF B, `106,482` UTF-8 B, `101,089` chars, SHA-256 `c6c586b1209a5fb39379eae2f9e66140ee69d36c8ab77f0d4751472d9f518e47`. All `/tmp/lar_g2/` temp files deleted after scanning.)*

## 5. Disclosed Residuals (for Gate 3)

- **`OpenAlex` & `Semantic Scholar`:** `OpenAlex` skipped (daily `HTTP 429`); `S2` returned `HTTP 429` immediately on `DOI:10.2168/LMCS-9(1:3)2013` (stopped without retry). *(Verify `audit-4`'s `23` S2 citers or re-check when `S2`/`OA` resets.)*
- **`DataCite`:** returned `total=2` for `"Counting CTL"` and `total=6` for `"one-counter" "disequality"`, but title-inspection follow-up timed out (**priority check for Gate 3!**).
- **`Zenodo`:** 3 queries timed out (`HTTP 0`).
- **`zbMATH Open API`:** timeouts on `one-counter+disequality` and `weighted+CTL+negative+weights`; `HTTP 502` on `one-counter+non-termination` and `one-counter+termination+NP`; `HTTP 404` on `au:Laroussinie+counting`.
- **Unscanned OA PDFs to consider in G3:** `Bollig–Quaas–Sangnier` (*CONCUR 2017*, *LIPIcs* 85:33:1–16, `NEXPTIME`-complete flat Freeze LTL — abstract/summary checked, verify it does not prove non-termination in `NP`), `Figshare 33895798` (*On the complexity of reachability problems in counter systems*), `arXiv:1102.2529v1` (probabilistic OCA 2011), and closed-access `FoSSaCS 2010` citers (titles verified via `OCv2 Meta`).
- **Broad registry tails / anti-bot:** `LTS` `100/942` and `100/2468`; `GH` `"Counting CTL"` (`176`); `DBLP` (Anubis PoW), `ECCC`, `MathSciNet`, `Google Scholar` skipped.
- **Gate 3 independence:** `watch-2` **MUST NOT** perform Gate 3 on `laroussinie-1211.4651-cctlpm-mc`.
