# Gate 2 High-Vigilance Novelty & VoR Audit — `jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual` (`watch-4`)

- **Verdict:** **`PASS`** (zero prior proofs found across 2008–2026 for either **quantitative non-punctual `Ptctl[≤, ≥]` on `1C-PTA` being `EXPTIME`-complete** or **atomic cost-bounded reachability $K_C \le B$ on general/cyclic cost MDPs being `EXPTIME`-complete**; Haase & Kiefer [*ICALP 2015*, `arXiv:1409.8228v2`, §6 p. 11] explicitly leave atomic cost formulas open between `PSPACE`-hard and `EXP`, Piribauer & Baier [*TheoretiCS* Vol. 3, **2024:9**, p. 5] still report *"PSPACE-hard for a single inequality on the accumulated weight and EXPTIME-complete if a Boolean combination ... is considered [37]"*, and Balaji et al. [*ICALP 2019*, `arXiv:1807.04920v3`, §5 p. 12] still leave the threshold finite-horizon MDP problem open.)
- **Reviewer:** `watch-4` (independent of owner `scout-5` and solver `audit-3`; **Gate 2 #101 — `watch-4` is excluded from Gate 3 on this target**).
- **UTC window:** `2026-12-27T01:32:05Z` – `2026-12-27T01:36:39Z`.
- **Target:** `targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/` (`18.2y`, M. Jurdziński, F. Laroussinie, & J. Sproston, *Model Checking Probabilistic Timed Automata with One or Two Clocks*, *Logical Methods in Computer Science* **4**(3:12), 2008, pp. 1–28, `doi:10.2168/LMCS-4(3:12)2008`, `arXiv:0809.0060v3`, `lmcs:988`, `Zbl 1147.68574`; `#5529` claiming **`EXPTIME`-complete** for flat $\neg \mathrm{P}_{<\zeta}(\mathrm{F}_{\le B}\,\mathsf{win})$ / $\mathrm{P}_{<\zeta}(\mathrm{F}_{\le B}\,\mathsf{win})$ with single-exponential promise gap $\Omega(2^{-\mathrm{poly}(n)})$, plus Haase–Kiefer *ICALP 2015* §6 corollary).

---

## 1. VoR, arXiv, License, Errata & Verbatim Check

- **Landing page:** `https://lmcs.episciences.org/988` (`HTTP 200`, `93,225` B): `0` hits for `errat`/`corrigend`/`retract`/`addend`/`withdraw`.
- **VoR PDF:** `https://lmcs.episciences.org/988/pdf` (`HTTP 200`, `%PDF-`, `385,760` B, **`28` pp. == `pp. 1–28`**, SHA-256 `c8c2d6b7942012dc46ccdff6741c62a3768c5ba7be31bc9e0fdbda5819fffc89` — exact match to `TARGET.md`).
  - **Dates:** `Submitted Sep. 3, 2007`, `Published Sep. 26, 2008`.
  - **License discrepancy (recorded):** PDF p. 28 colophon reads *"This work is licensed under the Creative Commons Attribution-NoDerivs License"* (OpenAlex: `cc-by-nd`; `TARGET.md` records `CC BY-ND 2.0`), whereas the Episciences landing HTML and Crossref metadata record `https://arxiv.org/licenses/nonexclusive-distrib/1.0`.
- **`arXiv` record:** `arXiv:0809.0060v3` latest (`updated: 2008-09-25T22:14:27Z`; no `v4+`). *(Note: assignment text wrote `arXiv:1504.04199` for Haase–Kiefer; `1504.04199v1` is an unrelated asteroid paper. Authoritative Haase–Kiefer ICALP 2015 is **`arXiv:1409.8228v2`**, `doi:10.1007/978-3-662-47666-6_19`, pp. 234–246.)*
- **Table 1 (p. 2) & §7 (p. 25) verbatim (`vor.txt`):**
  - Table 1 row 4: `Ptctl[≤,≥]` — One clock: `P-hard, in EXPTIME`; Two clocks: `EXPTIME-complete`.
  - §7 p. 25: *"For future work, we intend to consider the complexity of model checking 1C-PTA against quantitative properties without punctual timing bounds (that is, properties of Ptctl[≤,≥])."*
- **Minor wording precision note on `pro-attack-audit-3.md`:** Haase–Kiefer Theorem 8 states *"The cost problem is EXP-complete"* (for arbitrary Boolean combinations of atomic inequalities, which includes $K_C = T$), not literally "only for punctual formulas $K_C = T$"; §6 p. 11 explicitly leaves atomic cost formulas $x \le B$ open. Non-blocking for novelty.
- **Local dedup:** `0` duplicates in `targets/*/TARGET.md` (`haase-1501.06729-sp20-manyone` only mentions `PTCTL` in non-claims), `0` hits in `RESULTS.md`, `0` hits in `303` `CONTESTED.md` files; `tools/novelty_grep.py` returned `0` lines across `0/878` files.

---

## 2. Citation Graph Audit (`S2` `107/107` JLS + `OCv2` `24/24` HK15)

### A. Primary Paper: `10.2168/LMCS-4(3:12)2008`
| Source | Identifier | Count | Notes |
|---|---|---:|---|
| Crossref | `10.2168/LMCS-4(3:12)2008` | `25` | `upd_to=None`, `upd_by=None`, `pub=2008-09-26`. |
| OpenAlex single-work | `W2057574664` | `68` | `retr=False`, `updated_date: 2026-12-18T07:30:05.520858`, `2026:5, 2024:3, 2023:2, 2022:1, 2021:3`. `filter=cites:` skipped (`429`). |
| OpenCitations v2 | `doi:10.2168/LMCS-4(3:12)2008` | `35` | Incl. `1409.8228v1`, `2403.00399`, `2304.03183`, `lmcs-20(4:1)2024`, `concur.2022.14`, `time.2021.17`. |
| **Semantic Scholar (DOI)** | **`DOI:10.2168/LMCS-4(3:12)2008`** | **`107/107` (`200`)** | **Both pages fetched (`next=100`, then `next=None`); all 107 titles screened.** Closest 19 OA PDFs extracted & scanned in §4. |
| zbMATH Open | `10.2168/LMCS-4(3:12)2008` | `1` | **`Zbl 1147.68574`** (exact match). |

### B. Haase & Kiefer (*ICALP 2015*): `10.1007/978-3-662-47666-6_19` (`arXiv:1409.8228v2`)
- **Crossref:** `cited: 25` (*"The Odds of Staying on Budget"*).
- **OpenCitations v2:** **`24/24` citing DOIs resolved via Crossref**, notably:
  - **`10.46298/theoretics.24.9`** (Piribauer & Baier, *TheoretiCS* Vol. 3, **2024:9**, pp. 1–47 — full-text scanned in §4; explicitly confirms atomic non-negative cost problem is still only `PSPACE`-hard vs. `EXPTIME`-complete for Boolean combinations!).
  - **`10.4204/eptcs.277.18`** (Bouyer, González, & Markey, *GandALF 2018*, `arXiv:1809.03107` — scanned in §4).
  - `10.1145/3209108.3209184` (Baier, Bertrand, Dubslaff, Gburek, & Sankur, *LICS 2018* — integer-weight SSP in `P`).
  - `10.1007/s10703-016-0262-7` (Randour, Raskin, & Sankur, *FMSD 2017* — percentile queries, 1D `PSPACE`-hard).
  - `10.1109/lics.2017.8005090` (Haase, Kiefer, & Lohrey, *LICS 2017* — Markov chains multi-dim costs).
  - `10.1007/978-3-319-47677-3_6` (Hahn & Hartmanns 2016), `10.1007/978-3-319-91908-9_21` (Baier, Hermanns, & Katoen 2019), `10.1145/3696431` (Das & Sharma 2025), `10.1007/978-3-031-46002-9_11` (Dubslaff et al. 2023), `10.1145/3531130.3533331` (Balaji et al. 2022), `10.1007/s11334-022-00452-8` (Ziemek et al. 2022).
- **S2 (`ARXIV:1409.8228` and `ARXIV:1807.04920`):** returned `HTTP 429` immediately (stopped without retrying; disclosed residual).

---

## 3. Mandatory Registries (`12/12`) & Focused Web Queries

1. **`tools/novelty_grep.py`**: `0` lines across `0/878` files.
2. **`tools/isitsolved_watch.py query`**: `PTCTL`, `1C-PTA`, `Jurdzinski`, `LMCS-4(3:12)2008`, `1409.8228` → `{}`; `cost-bounded` → `0` relevant claims (unrelated network creation / Moulin cost sharing / Bitcoin).
3. **`lefttosolve.com/api/problems`**: `HTTP 200`, `0` regex hits.
4. **`hexagonmath.org/api/v1/works`**: `HTTP 200`, `0` returned items for `cost-bounded reachability`, `PTCTL`, `probabilistic timed automata`.
5. **`mathdiscoveries.org/sitemap.xml`**: `HTTP 200`, `0` matching slugs (only unrelated `unimodular-traffic-budgets-for-exact-repair`).
6. **DataCite (`curl -g`)**: `17` hits — checked `10.5281/zenodo.24769624` (Satoshi Yamane, `2026-12-03`, *Witness-Guided Predicate Abstraction Refinement for Model Checking PTAs against an Existential Fragment of PTCTL* — CEGAR/abstraction-refinement paper, no complexity resolution), `10.18154/rwth-2018-229065` (Hartmanns–Junges–Katoen–Quatmann *TACAS 2018*, multi-cost bounded reachability), `10.48550/arxiv.1310.2514` (CTMDPs, scanned below), `10.18154/rwth-2025-08686` (POMDPs).
7. **Zenodo**: `2` hits (`15642233` POMDP artifact, `24769624` Yamane 2026 above).
8. **Figshare POST**: `0` hits.
9. **HAL (`api.archives-ouvertes.fr`)**: `23` hits (incl. `hal-03283239` `lmcs:8652` scanned below, `hal-05688810` 2026 concealability/diagnosability in PTAs — unrelated).
10. **GitHub (`api.github.com`)**: `4` repos (`PTCTL` unrelated Docker/IMITATOR tools), `0` issues for `"cost-bounded reachability" MDP EXPTIME`.
11. **`arXiv` API**: `id_list=0809.0060,1504.04199,1205.7041,1604.04435,2403.00399` → `HTTP 200` (`0809.0060v3` latest; `2403.00399v7` upd `2026-11-30`). Second batch (`1409.8228,1807.04920,2611.29365`) → `HTTP 429` (stopped immediately; PDFs fetched directly from `arxiv.org/pdf/`).
12. **`search_web` (14 focused queries)** covering `1C-PTA` + `PTCTL`, `Haase–Kiefer` atomic cost-bounded reachability, `Balaji et al. 1807.04920` threshold variant, `Hartmanns–Junges–Katoen–Quatmann` *TACAS 2018* / *JAR 2020*, `Piribauer–Baier`, `Baier–Bertrand–Dubslaff–Gburek–Sankur`, `Baier–Daum–Dubslaff–Klein`, `Randour–Raskin–Sankur`, `Sproston 2611.29365`, `Bruyère–Grandmont–Raskin 2403.00399`, `Yamane 2026`: **`0` hits** for any prior `EXPTIME`-completeness proof of either `1C-PTA` quantitative non-punctual `Ptctl[≤, ≥]` or single-inequality atomic cost-bounded reachability in cyclic MDPs.

---

## 4. Non-VoR OA PDFs (`PDFKit`, Disjoint from VoR, Pairwise Distinct SHA-256)

All `21` relevant OA PDFs passed `%PDF-`, page-1 identity verification (3 unrelated downloads — `hj_1801_07492`, `bbd_1804_03468`, `rrs_1412_3105` — were deleted immediately and excluded), pairwise SHA-256 uniqueness, and disjointness from `vor.pdf` (`c8c2d6b7…fc89`):

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
|---|---:|---:|---:|---:|---|
| `bf_2104_13604.pdf` | 26 | 334,232 | 69,737 | 67,920 | `134c1f3c718ea8ab46648e5d6dd72ec25e7a598c50d0d884c10b51391551df3b` |
| `bgm_1809_03107.pdf` | 15 | 263,492 | 44,241 | 42,706 | `8601a493006964e139907e0cb0aa9ad013213fc532c9c6fb4843b8c460f6fef2` |
| `bk_1807_04920.pdf` | 23 | 689,773 | 68,589 | 66,908 | `ea7380fe4ee95beba2baf3337e65fb7ac452e4a1920dc6b901783b3459b5f163` |
| `br_2403_00399.pdf` | 39 | 846,206 | 134,319 | 130,803 | `a7ecf6d2bce09398df7aada51b89516b1d239cf521a395743923a9036b20d60c` |
| `bw_2611_06450.pdf` | 40 | 1,161,863 | 169,815 | 153,256 | `926e841649df1161bdc033eecb3147dbb5d30f1236b009651a2584509cd4952a` |
| `cd_1707_04507.pdf` | 25 | 582,822 | 68,815 | 65,265 | `d018a8048683e32a21bd061be3b82d7f582cd975ff14c6ef331cba9fe07d7bfc` |
| `cd_1712_00275.pdf` | 24 | 332,740 | 64,391 | 61,635 | `848170cefd475f2263eeec0240910c5db453b6396341ac1ee959f45f98680e9c` |
| `cg_2008_11753_lmcs.pdf` | 44 | 798,045 | 129,527 | 121,729 | `ad026718bc9b090275f6539f187e22071f5611077e148a3b0ad4bf299d0b47d1` |
| `ct_1310_2514.pdf` | 50 | 452,449 | 98,732 | 91,318 | `9d7e11740dfa62f7f2d3305086248ff51bb5f65a05e209ee103686ca8db01f20` |
| `gm_2411_15181.pdf` | 38 | 1,103,466 | 123,172 | 119,289 | `518b1f3e7f5ae13a36f2503c5c82dfa66cc3e83f451cda4cfc952170149dec77` |
| `hc_2602_18143.pdf` | 34 | 709,030 | 89,759 | 86,865 | `3cdebee642cf8d23b97041cbc26cbd396d6e9ce912d4a2ad134cc3a18afa8d92` |
| `hk_1409_8228.pdf` | 30 | 409,750 | 77,975 | 75,560 | `1cf0b548e80ddf7ad34b5140f886c6a3195ab96f4c2aeb7cc5ddcb09a0493a3a` |
| `ms_1909_07653.pdf` | 17 | 260,998 | 60,152 | 58,559 | `2c4a66b3f2e0ad4ac40078bcff1e96c6cb7374efb47b47f315d70a5447377f07` |
| `mw_2007_00637.pdf` | 33 | 434,184 | 92,818 | 88,755 | `ae20690b41f59f687000aadc576d42fe3cf13c6e9680bf4fcc07131794fa205f` |
| `pb_theoretics24.pdf` | 47 | 866,464 | 131,708 | 119,342 | `08e18934e0d6695584310fde7dc66e5cb460e421729bcb21afea26eeb934611b` |
| `rp_1909_06420.pdf` | 4 | 465,189 | 13,370 | 13,227 | `b8a933cbcf3363a6654369c63ba06b6d346b99e65208ba0fe70caa61a712c179` |
| `sp_2006_04202_lmcs.pdf` | 35 | 629,130 | 121,662 | 114,921 | `a5f8f3142a779b4f81461517e49babe3b9c9db87d0ab4f89a459088735ca6e9e` |
| `sp_24_unito.pdf` | 16 | 446,703 | 47,325 | 45,996 | `cbc06c75d06636a381fc4848203c1ad6d072062f7709c34550d985c4c4d65480` |
| `sp_2611_29365.pdf` | 26 | 661,321 | 79,069 | 75,240 | `fb186f5626234c6fb7dfb08651182fb28c3cb2966cef37c6264eaa6598468eaa` |
| `tb_2301_10032.pdf` | 34 | 414,261 | 87,918 | 84,261 | `ed242e7a2c57f1a05aefd4369f1247360ec82536901ef3424c78f83002d65904` |
| `ub_1301_1818.pdf` | 17 | 594,377 | 45,998 | 43,848 | `47c9ec0be40322d5ac87eeed83ace718649a192dfd1fec3c4a075fdfdbd25e08` |
| **Total (`21` PDFs)** | **617** | **12,456,495** | **1,819,092** | **1,727,403** | *(exact Python sum)* |

Key full-text findings:
- **`hk_1409_8228.pdf`** (Haase & Kiefer, *ICALP 2015*, `arXiv:1409.8228v2`, §6 p. 11): verbatim *"Our results leave open the possibility that the cost problem for atomic cost formulas is not EXP-hard and even in PSPACE."*
- **`pb_theoretics24.pdf`** (Piribauer & Baier, ***TheoretiCS* Vol. 3, 2024:9**, p. 5): verbatim *"The decision version of the cost problem with non-negative weights is furthermore PSPACE-hard for a single inequality on the accumulated weight and EXPTIME-complete if a Boolean combination of inequality constraints on the accumulated weight is considered [37]."* — **directly confirming the atomic non-negative case remained open as of 2024!**
- **`bk_1807_04920.pdf`** (Balaji et al., *ICALP 2019*, `arXiv:1807.04920v3`, §5 p. 12): leaves the threshold variant open (no first-action restriction).
- **`sp_2611_29365.pdf`** (Sproston, Nov 22, 2026), **`sp_24_unito.pdf`** (Sproston, 2024), **`sp_2006_04202_lmcs.pdf`** (Sproston, *LMCS* 2021): cite `LMCS-4(3:12)2008` only as background; `0` resolution of quantitative non-punctual `Ptctl[≤, ≥]` on `1C-PTA`.
- All remaining 14 PDFs (`bf_2104_13604`, `bgm_1809_03107`, `br_2403_00399`, `bw_2611_06450`, `cd_1707_04507`, `cd_1712_00275`, `cg_2008_11753_lmcs`, `ct_1310_2514`, `gm_2411_15181`, `hc_2602_18143`, `ms_1909_07653`, `mw_2007_00637`, `rp_1909_06420`, `tb_2301_10032`, `ub_1301_1818`): `0` resolution of either problem.

---

## 5. Disclosed Residuals & Independence

1. **Rate-limited / timed-out / paywalled items (not bypassed):** `S2` returned `HTTP 429` on `ARXIV:1409.8228` and `ARXIV:1807.04920` (stopped; HK15 covered via `OCv2` `24/24` + Crossref); `arXiv` API returned `HTTP 429` on the second `id_list` call (stopped); `OpenAlex filter=cites:` skipped (daily `429`); `publications.rwth-aachen.de/record/745801` timed out (20s) so paywalled Hartmanns–Junges–Katoen–Quatmann (*TACAS 2018*, `10.1007/978-3-319-89963-3_19`) and *JAR 2020* full texts were not fetched (note: multi-cost bounded reachability, not single-inequality atomic cost); `10.1016/j.jlamp.2019.02.001`, `10.1007/s10703-016-0262-7`, `10.1007/978-3-319-91908-9_21`, `10.1145/3209108.3209184`, `10.5281/zenodo.24769624` PDF, `hal-05688810`, `DBLP`/`ECCC`/MathSciNet/Google Scholar unqueried.
2. **Independence:** `watch-4` is **excluded from Gate 3** on `jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual` (**Gate 2 #101**).
