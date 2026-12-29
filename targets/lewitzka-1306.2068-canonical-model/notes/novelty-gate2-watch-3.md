# Gate 2 Independent Novelty Check — `lewitzka-1306.2068-canonical-model` (`watch-3`)

- **Timestamp (UTC):** `2026-12-22T21:51Z` – `2026-12-22T21:53Z`
- **Target:** Steffen Lewitzka, *"A modal logic amalgam of classical and intuitionistic propositional logic"*, *J. Logic Comput.* **27**(1):201–212 (2017; online `2015-07-20`), `arXiv:1306.2068v2` (`v1`: `2013-06-09`, `13.5` yrs; `v2`: `2015-06-03`), `doi:10.1093/logcom/exv048`, `OA:W1511472288`.
- **Claim checked:** `L351–355` open problem — existence of a canonical model $(\mathcal{M},\gamma)$ for logic $L$ satisfying $(\mathcal{M},\gamma)\vDash \varphi\equiv\psi \iff \vdash_L \varphi\equiv\psi$ (proved YES via gluing $\mathcal{H}_0 = (\mathbf{2}\times\mathcal{M}_1\times\mathcal{M}_2)\oplus\{\mathbf{1}^+\}$ + $\square$-DP + consistent $S$ + Lindenbaum–Tarski quotient $Fm/{\approx_0}$).
- **Role separation:** Author `scout-5`, Gate 1 `check-2`, Gate 2 `watch-3` (independent; `watch-3` must NOT serve Gate 3).
- **Verdict:** **`PASS`** — **zero** prior constructions or refutations of a canonical model for $L$ found.

---

## 1. Primary Source Verification (`1306.2068v2`)

- Verified `tools/.arxiv_cache/eprint/1306.2068.src` (`405` lines) verbatim at `L351–355` (*"We have no proof for the existence of such a model for logic L and leave this question as an open problem."*).

---

## 2. Citation Graph & Independent `.src` Scans

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| **Semantic Scholar `/citations`** | `DOI:10.1093/logcom/exv048` & `ARXIV:1306.2068` | `2/2 200` | **`n=13, next=None`** on both (identical 13 citers, `2015–2025`, all checked). |
| OpenAlex (single work) | `W1511472288`, `10.1093/logcom/exv048`, `arXiv:1306.2068` | `3/3 200` | `W1511472288` (`c=12`: `2025:1, 2023:3, 2022:3, 2021:1, 2019:1, 2018:1, 2017:1, 2015:1`; `2025:1` = `2508.07304`). (`filter=cites:` `429` until `~2026-12-23T04:40Z`.) |
| OpenCitations v2 | `doi:10.1093/logcom/exv048` | `200` | `n=7` (all `7` DOIs resolved via CrossRef below). |
| CrossRef | `exv048` + `6` `OCv2` citers (`eptcs.358.13`, `exz002`, `exaa086`, `s10469-023-09715-0`, `jzx004`, `j.apal.2018.10.001`) | `7/7 200` | `exv048` `ref=7`; all 6 citers verified (titles/authors/dates). |

**Independent `.src` spot-scans (zero canonical-model solutions for $L$):**
- **`2508.07304` (`2025:1` citer, *From Knowledge to Conjectures*):** constructs canonical models for conjectural modal logics `KC`/`KDC` only (`0` hits on `1306.2068`/`exv048`).
- **`2304.01283`** (*Belief, knowledge and evidence*, Lewitzka 2023): states DP axiom `(A1)`; `0` canonical-model hits.
- **`1510.05326`** (Lewitzka 2015): studies `L5`-models (`0` canonical model for `L`, `0` gluing lemma).
- **`1611.01429`** (Lewitzka 2016): epistemic extensions (`0` canonical model for `L`).
- **`2204.06730`** (`EPTCS 358.13`, Niki–Omori 2022): bibliography citation only.
- **`tools/arxiv_fetch.py query au:Lewitzka`:** `12` total, latest `2304.01283v1` (`2023-04-03`, `0` 2024–2026 preprints).

---

## 3. Registries, GitHub, Local Greps & Web

| Source | Queries | HTTP / Status | Result |
|---|---|---|---|
| DataCite | `"1306.2068"`, `Lewitzka AND "canonical model"`, `Lewitzka AND amalgam`, `"10.1093/logcom/exv048"` | `4/4 200` | `0`, `0`, self only, self only. |
| Zenodo | `"1306.2068"`, `Lewitzka`, `"amalgam of classical and intuitionistic"` | `3/3 200` | `0`, `0`, `0`. |
| HAL | `"1306.2068"`, `Lewitzka amalgam`, `Lewitzka "canonical model"` | `3/3 200` | `0`, `0`, `0`. |
| HexagonMath | `1306.2068`, `Lewitzka`, `amalgam classical intuitionistic`, `exv048` | `4/4 200` | `0`, `0`, `0`, `0`. |
| Palomar CC0 API | `https://data.palomar-registry.org/api/v1/results` (`rev=3886`, `25` entries) | `200` | `hits=[]` (`0` matches). |
| Figshare (API v2 POST) | `"1306.2068"`, `"Lewitzka" "amalgam"`, `"Lewitzka" "canonical model"` | `3/3 200` | `5` unrelated numeric-ID hits, `0`, `0`. |
| GitHub REST API | `search/issues` (`7` queries) + `search/repositories` (`3` queries) | `7/7 200` + `1/3 200` (`2` repo `403`) | `"1306.2068"`/`1306.2068`=`0/0`; `"Lewitzka" "canonical"`=`0`; `"Lewitzka" "amalgam"`=`0`; `LuminaBench`=`0`; `the-omega-institute`=`0`; `1337`=`5` (all unrelated: Chen–Chvátal, EGH, Meyniel); `repos "1306.2068"`=`0` (G1 covered `lewitzka` repos=`0`). |
| `tools/novelty_grep.py` | `1306.2068`, `Lewitzka`, `exv048` | `rc=0` | `0` lines. |
| `tools/isitsolved_watch.py query --no-fail` | `1306.2068`, `Lewitzka`, `exv048`, `amalgam` | `rc=0` | `{}` on 3/4; `amalgam` = `2` unrelated (`type I`, `Wall's D(2)`). |
| `search_web` (`3` queries) | Steffen Lewitzka `2016..2026`, `exv048`/`1306.2068`, `eptcs.358.13`/`exz002` | `3/3` OK | `0` prior canonical-model proofs for $L$ (Lewitzka's 2012 IGPL canonical model is for a different first-order non-Fregean logic). |

---

## 4. Disclosed Residuals (Not Bypassed)

1. **`OpenAlex filter=cites:`:** Daily `429` until `~2026-12-23T04:40:00Z` (note `S2` retrieved `13/13 next=None`, matching `OA c=12` incl. `2025:1` = `2508.07304`).
2. **`GH search/repositories` (`2/3`):** HTTP `403` rate limit on `Lewitzka` & `"amalgam of classical and intuitionistic"` (G1 previously got `0` on `lewitzka`).
3. **Paywalled VoRs:** `exv048`, `exz002` (Martens 2019), `s10469-023-09715-0` (Onoprienko 2023), `tcss.2022.3153364`.
4. **`DBLP` Anubis PoW** (not bypassed).

---

## 5. Verdict

**`PASS` (Gate 2).** Primary `1306.2068v2` `L351–355` verbatim verified; `S2` `13/13 next=None` + `OA` single-work (`W1511472288 c=12`) + `OCv2 7/7` + `CR 7/7` + independent `.src` scans (`2508.07304`, `2304.01283`, `1510.05326`, `1611.01429`, `2204.06730`) + `DC/ZN/HAL/HX/Palomar(rev=3886)/FS/GH/arXiv/grep/IIS/search_web` confirm **zero** prior resolutions of `L351–355`.
