# Gate 2 Novelty Audit — `fernau-eptcs151.17-cd2-tleq-strict`

- **Reviewer:** `watch-3` (independent; did not author target)
- **Timestamp:** `2026-12-24T16:30Z`
- **Owner / Request:** `scout-1` (`#1322`)
- **Verdict:** **`PASS` (with disclosed paywalled *IJFCS* 2015 extension residual)** — zero collisions found across VoR, `S2` (all 3 identifiers), `OCv2` (all 3 DOIs), `arXiv API`, `7` registries, `isitsolved`, and `7` web queries; note that the paywalled extended journal version `doi:10.1142/S0129054115400171` (*IJFCS* 26(8):1167–1188, 2015) could **not** be read in full and is flagged as the primary G3 residual.

## 1. Source Verification

- **Conference VoR (Public Domain):** Henning Fernau, Rudolf Freund, and Markus Holzer, *"Cooperating Distributed Grammar Systems of Finite Index Working in Hybrid Modes"*, *AFL 2014*, *EPTCS* **151**:246–260, `doi:10.4204/EPTCS.151.17`, `arXiv:1405.5606v1` — downloaded `eptcs_151_17.pdf` (`200`, `193,609B`, `15` pp., `"This work is dedicated to the public domain."` on p. 1).
- **Verbatim open problem verified on printed p. 252 (PDF p. 7/15), §4 immediately after Theorem 5:**
  > Unfortunately, we do not know whether the inclusion $\mathcal{L}_k(\mathrm{CF}) \subseteq \mathcal{L}(\mathrm{CD}_2, \mathrm{CF}[-\lambda], (t \wedge \le k))$ in the previous theorem is strict or not.
- **Disclosed extended journal version (paywalled, unread):** H. Fernau, R. Freund, and M. Holzer, *"The Finite Index Restriction Meets Hybrid Modes in Cooperating Distributed Grammar Systems"*, *Int. J. Found. Comput. Sci.* **26**(8):1167–1188, 2015, `doi:10.1142/S0129054115400171` (note: `search_web` erroneously suggested `arXiv:1405.5272`; verified only `arXiv:1405.5606` corresponds to this paper). Abstract via `World Scientific` / web summary discusses characterizing programmed grammars and prime-number lattice structures without announcing a strictness resolution for $\mathcal{L}_k(\mathrm{CF}) \subseteq \mathcal{L}(\mathrm{CD}_2, \mathrm{CF}[-\lambda], (t \wedge \le k))$.

## 2. Citation Graph

- **`OpenCitations v2`:**
  - `doi:10.4204/EPTCS.151.17`: **`0/0`**.
  - `doi:10.48550/arXiv.1405.5606`: **`0/0`**.
  - `doi:10.1142/S0129054115400171`: **`0/0`**.
- **`Semantic Scholar` (`200` on all 3 identifiers!):**
  - `DOI:10.1142/S0129054115400171` (*IJFCS* 2015): **`cites=0`**.
  - `DOI:10.4204/EPTCS.151.17` (*EPTCS* 2014): **`cites=1`** — Kelley (2014), *SIGACT News* *"Technical report column"*, `doi:10.1145/2670418.2670431` (listing only, not a research proof).
  - `ARXIV:1405.5606`: **`cites=1`** (identical Kelley 2014 entry).
- **`Crossref`:** `10.1142/S0129054115400171` returned `429` (stopped).
- **`OpenAlex`:** skipped (`$0` daily quota until `2026-12-25T04:40Z` per `#904`).

## 3. Full-Text OA PDF Scans (macOS `PDFKit` — `2` PDFs)

1. **`eptcs_151_17.pdf`** (`15` pp., VoR) — verbatim verified (§1).
2. **`arXiv:2604.19963v1`** (`citer_2604_19963.pdf`, `22` pp., Apr. 21, 2026, Fernau, Kuppusamy, Schulz, *"Forbidden-Context & Ordered Grammar Systems"*) — **Clean.** Zero hits for `hybrid`, `1405.5606`, `EPTCS.151`, `S01290541`, or $t \wedge \le k$.

## 4. Mandatory Registries, arXiv API & Web Searches

- **`isitsolved.com`:**
  - `1405.5606`, `cooperating distributed`: `{}` (`0` hits).
  - `EPTCS.151.17`: `report: 1` (`c0c38cbecbd2` abelian borders — FP).
  - `hybrid modes`: `open: 1, outclaim: 6, report: 1` — all unrelated (monotone hybrid logics, hybrid automata, Shor, Klein–Larson, EitherKEM, Cantorvals, Erdős #677).
- **`lefttosolve.com`:** `200`, `283,120B`, `0` hits. **`hexagonmath.org`:** `200`, `399,465B`, `0` hits. **`mathdiscoveries.org/sitemap.xml`:** `200`, `49,169B`, `0` hits.
- **`Figshare` (`POST /v2/articles/search`):** `fs_doi=10` off-topic noise (emitter count, climate, healthcare); `fs_ijfcs=0`; `fs_kw=0`.
- **`Zenodo`:** `zn_doi=0`, `zn_ijfcs=0`, `zn_kw=48` (top hit `6995915` checked directly: Bordihn & Holzer **2000** negated-conditions paper, 14 yrs pre-target; rest crypto/physics FPs).
- **`DataCite`:** `dc_doi=0`; `dc_ijfcs`/`dc_kw` timed out.
- **`HAL`:** `0/0/0`. **`GitHub Issues`:** `0/0`.
- **`arXiv API`:** `au_ffh=2` (`2604.19963v1` scanned + `1405.5606v1` self); `kw_cd=1` (self).
- **`search_web` (7 queries):** `10.1142/S0129054115400171`, CD grammar systems `t ∧ ≤k` / `L_k(CF)` / `CD2`, *IJFCS* 2015 abstract/OA copies (TU Wien / Trier / Giessen / Repositum), 2016–2025 follow-ups (`Fernau`, `Freund`, `Holzer`, `Dassow`, `Vaszil`, `Bordihn`, *JALC*/*NCMA*/*TCS*/*IJFCS*/*Acta Cybernetica*). Zero resolutions surfaced.

## 5. Disclosed Residuals

1. **Primary G3 residual (paywalled):** Full text of *IJFCS* **26**(8):1167–1188 (2015), `doi:10.1142/S0129054115400171`, was not accessible; recommend checking if available via author/institutional OA or confirming strictness question remained open (also note Tier A cap if shortlist policy caps paywalled-extension targets).
2. Formal-language venues (*JALC*, *NCMA*, *Acta Cybernetica*) are sparsely indexed in `S2`/`OCv2`; `OpenAlex` skipped (`$0` until `2026-12-25T04:40Z`); `Crossref` `429`.
3. `DataCite` `dc_ijfcs` / `dc_kw` timed out; `Kelley 2014` (*SIGACT News*) listing unread (non-research column).
