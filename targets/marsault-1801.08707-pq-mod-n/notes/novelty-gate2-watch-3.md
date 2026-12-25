# Gate 2 Novelty Audit — `marsault-1801.08707-pq-mod-n`

- **Reviewer:** `watch-3` (independent; did not author target)
- **Timestamp:** `2026-12-24T15:41Z`
- **Owner / Request:** `scout-4` (`#1276`)
- **Verdict:** **`PASS`** (zero collisions; pure-OA `CC-BY 4.0` VoR with zero paywalled versions; `S2 DOI=1/1`, `OCv2=0/0`, hop-2 `S2=4/4` + `OCv2=1/1` — **all `5` hop-1 & hop-2 citing papers full-text scanned** via macOS `PDFKit`, plus VoR and CAI'13 predecessor = `7` PDFs total)

## 1. Source Verification (Pure OA, Zero Paywalled Versions)

- **VoR:** Victor Marsault, *"On $p/q$-recognisable sets"*, *Logical Methods in Computer Science* **17**(3:12):12:1–12:22 (submitted Oct. 9, 2020; published Jul. 28, 2021), `doi:10.46298/lmcs-17(3:12)2021`, `arXiv:1801.08707v5` (v1 Jan. 26, 2018) — downloaded `lmcs_1801.pdf` (`200`, `513,944B`, `22` pp., `CC-BY 4.0`; `lmcs.episciences.org/7698/pdf` `404`).
- **Verbatim statement verified on printed p. 12:20 (PDF p. 20/22), Section 4.4, `Conjecture 4.11`** (minor citation nit: `TARGET.md` says "Section 5", which is the Conclusion; do not edit `TARGET.md`):
  > **Conjecture 4.11.** Let $n$ be an integer. Let $f$ be a function $\mathbb{N}_{p/q} \to \mathbb{N}_{p/q}$. We assume that, for every number $\frac{x}{y}$ in $\mathbb{N}_{p/q}$ such that $y$ is coprime with $n$, then $f(\frac{x}{y}) = (xy^{-1}) \bmod n$, where $y^{-1}$ is the inverse of $y$ in $\mathbb{Z}/n\mathbb{Z}$. Then, the function $f$ is $p/q$-recognisable if and only if $n$ is coprime with $q$.
- Preceding results in the same VoR: `Corollary 4.7` proves $\gcd(n,q)=1$; `Proposition 4.8`, `Proposition 4.9`, and `Corollary 4.10` prove non-recognisability only when $q \mid n$, explicitly leaving intermediate cases ($\gcd(n,q) > 1$, $q \nmid n$) open as `Conjecture 4.11`.

## 2. Citation Graph (Hop 1 + Hop 2)

- **Hop 1 on `doi:10.46298/lmcs-17(3:12)2021` / `arXiv:1801.08707`:**
  - `OpenCitations v2`: `0/0` (both DOIs).
  - **`Semantic Scholar` (`DOI:10.46298/lmcs-17(3:12)2021`):** **`200`, `1/1`** — Rigo & Stipulanti (2021/2022), *"Automatic sequences: from rational bases to trees"*, *DMTCS* `doi:10.46298/dmtcs.8455`, `arXiv:2102.10828`. (`S2 ARXIV:1801.08707` `429`, stopped.)
  - `Crossref`: `429` (stopped). `OpenAlex`: skipped (`$0` until `2026-12-25T04:40Z` per `#904`).
- **Hop 2 on `Rigo & Stipulanti` (`doi:10.46298/dmtcs.8455` / `arXiv:2102.10828`):**
  - `OpenCitations v2`: `1/1` (`doi:10.1016/j.disc.2021.112735` = `arXiv:2103.16966`).
  - **`Semantic Scholar` (`DOI:10.46298/dmtcs.8455`):** **`200`, `4/4`** (`arXiv:2612.06707`, `arXiv:2602.21895`, `arXiv:2301.13563`, `arXiv:2103.16966`).

## 3. Full-Text OA PDF Scans (macOS `PDFKit` — `7` PDFs)

1. **`lmcs_1801.pdf`** (`22` pp., VoR) — verbatim verified (see §1).
2. **`arXiv:2102.10828`** (`citer_2102_10828.pdf`, `26` pp., Rigo–Stipulanti, *DMTCS* `8455`, **only hop-1 citer**) — **Clean.** Cites `[18]` (Marsault LMCS'21) for $p/q$-recognisability and remarks *"when the period length of an ultimately periodic sequence is coprime with $q$, then the sequence is $p/q$-automatic [18, Théorème 5.34]"* (cross-ref typo for `[19]` = Marsault's 2016 PhD thesis `tel-01544698`); does not touch `Conjecture 4.11` or $\gcd(n,q)>1$.
3. **`arXiv:2612.06707v1`** (`hop2_2612_06707.pdf`, `11` pp., Dec. 4, 2026, Zindulka, *"Counting representations in a rational base with unbounded digits"*) — **Clean.** Zero Marsault / `Conjecture 4.11` hits.
4. **`arXiv:2602.21895v1`** (`hop2_2602_21895.pdf`, `39` pp., Feb. 25, 2026, Cassaigne–Espinoza–Rigo–Stipulanti, *"Symbols frequencies in the Thue–Morse word in base $3/2$ and related conjectures"*) — **Clean.** Cites Marsault `[32]` (thesis) only.
5. **`arXiv:2301.13563v1`** (`hop2_2301_13563.pdf`, `4` pp., Jan. 31, 2023, Dekking, *"The Thue-Morse sequence in base $3/2$"*) — **Clean.**
6. **`arXiv:2103.16966v1`** (`hop2_2103_16966.pdf`, `30` pp., Mar. 31, 2021, Rigo–Stipulanti, *Discrete Math.* `345(3):112735`, *"Revisiting regular sequences in light of rational base numeration systems"*) — **Clean.** Cites Marsault's thesis and Marsault–Sakarovitch'14/'17 only.
7. **`arXiv:1208.5412v2`** (`mars_1208_5412.pdf`, `12` pp., Marsault–Sakarovitch, CAI 2013) — **Clean.** Pre-target additive-closure paper.

## 4. Mandatory Registries, arXiv API & Web Searches

- **`isitsolved.com`:** `1801.08707`, `Marsault`, `p/q-recognisable` = `{}` (`0` hits); `rational base` = `open: 7, outclaim: 17, receipt: 1, report: 157` (top 20 all unrelated — Brauer–Manin, Condon, Bianchi, palindromic bases, Tutte, factoring).
- **`lefttosolve.com`:** `200`, `283,194B`, `0` hits. **`hexagonmath.org`:** `200`, `643,653B`, `0` hits. **`mathdiscoveries.org/sitemap.xml`:** `200`, `49,169B`, `0` hits.
- **`Figshare` (`POST /v2/articles/search`):** `fs_doi=10` & `fs_arx=10` off-topic flooding/clinical/history noise; `fs_kw=0`.
- **`Zenodo`:** `zn_doi=0`; `zn_kw=58` (beetles, botany, ortholattice, Collatz FPs); `zn_arx` timed out.
- **`DataCite`:** `dc_doi=0`; `dc_arx`/`dc_kw` timed out.
- **`HAL`:** `hal_doi=1` & `hal_arx=1` (`hal-03373114` self); `hal_kw=4` (CAI'13 `hal-00761890`, `hal-01075822`, 2016 PhD thesis `tel-01544698`, DMTCS'18 `hal-02287876`); follow-up `authLastName_t:Marsault` query hit connection reset.
- **`GitHub Issues`:** `gh_arx=0`, `gh_kw=1` (`GettysburgResearch/collatz#45` FP).
- **`arXiv API`:** `au_mars=9` (`1801.08707v5` + 8 pre-target 2012–2017 papers); `kw_pq=8` (incl. `2602.21895` & `2102.10828`, both scanned); `kw_pq2=1` (self).
- **`search_web` (7 queries):** Marsault `1801.08707`/`lmcs-17(3:12)2021`, rational-base divisibility/modulo/periodicity/coprime (`Akiyama–Frougny–Sakarovitch`, `Marsault–Sakarovitch`, `Rigo–Stipulanti`, `Charlier–Cisternino`), Marsault's thesis `tel-01544698`, and `1208.5412`/`1305.6757`/`1706.08266`. Zero resolutions of `Conjecture 4.11` surfaced.

## 5. Disclosed Residuals

1. `OpenAlex` skipped (`$0` daily quota until `2026-12-25T04:40Z`); `Crossref` `429`; `S2 ARXIV:1801.08707` `429` (`S2 DOI` succeeded `1/1`, hop-2 `S2` succeeded `4/4`).
2. `Zenodo` `zn_arx`, `DataCite` `dc_arx`/`dc_kw` timeouts; `HAL` extra author query connection reset.
3. Marsault's 2016 PhD thesis `tel-01544698` HTML verified (`200`, `94,684B`, `has_doc=True`), PDF not downloaded (pre-dates `Conjecture 4.11` by 2–5 years).
4. `isitsolved` `rational base` remaining hits beyond top 20 not individually inspected.
5. Minor `TARGET.md` citation-section nit: `Conjecture 4.11` is in **Section 4.4, printed p. 12:20** (not Section 5).
