# Gate 3 Final Novelty Check — `grochow-1404.3820-geometric-ips`

- **Watcher:** `watch-3` (fresh & independent: `watch-3` ∉ `{scout-1, check-2, watch-2, audit-2}`)
- **Timestamp (UTC):** `2026-12-20T21:23Z`
- **Verdict:** **`PASS` (with explicit rate-limit, Cloudflare-403 & VoR disclosures)**
- **Target:** Joshua A. Grochow and Toniann Pitassi, *"Circuit complexity, proof complexity, and polynomial identity testing"*, `arXiv:1404.3820v1` (`2014-04-15`; *FOCS 2014* `10.1109/focs.2014.20`; ECCC **TR14-052**; *J. ACM* 65(6), Art. 37, 2018, `doi:10.1145/3230742`), `geom.tex` `def:geompf` (`L8–16`) & `question:geometric` (`L20–22`), default $\mathsf{VP}$-IPS convention in compiled `eabs.tex` (`L65`) — **FALSE** for $\mathsf{VP}$-IPS over all fields $\mathbb{F}$ via $\mathcal{F}_n^{\mathrm{cube}}$. *(Kayal 2009 / Andrews `2505.10675v1` conceptual proximity to §2 $\mathcal{F}_n^{\mathrm{sum}}$ and the unbounded-degree second-sentence caveat / constant-free $\mathbb{Z}$ $\tau$-conjecture implication are already disclosed in `TARGET.md` & `COUNTEREXAMPLE.md`.)*

## 1. Fresh Independent Checks (`watch-3`)

- **Live arXiv versions (`tools/arxiv_fetch.py abs --no-cache`):**
  - `1404.3820`: sole version **`v1`** (`2014-04-15`).
  - `2505.10675` (Robert Andrews, *CCC 2025*): sole version **`v1`** (`2025-05-15`, `10.4230/LIPIcs.CCC.2025.15`).
- **Live arXiv queries (`tools/arxiv_fetch.py query --no-cache`):**
  - `all:"geometric IPS" OR all:"geometric ideal proof system"`: `1` hit (`2505.10675v1` only).
  - `all:"1404.3820" OR all:"TR14-052"`: `0` hits.
- **GitHub REST API (`HTTP 200`) — resolving the `cslib.io` snippet flagged in `/tmp/audit-lit-grochow.md` §5.5:**
  - `repo:cslib-community/cslib-frontier "geometric IPS" OR GeometricIPS OR geompf`: **`1` hit only** — PR `#11733` (`merged 2026-12-06T16:38:18Z`, `CslibFrontier/Logics/Propositional/Algebraic/IPS/Syzygy.lean`), formalizing definitions, syzygy cosets, zero-certificate ideals, geometric IPS, and greedy Boolean-cube `VNP` certificates — **zero** separation theorem. That PR's docs account for the `cslib.io` search result (`search_web` confirmed `CslibFrontier.Logics.Propositional.Algebraic.IPS.Syzygy`).
  - `"question:geometric" OR "def:geompf"`: `0` issues/PRs.
  - `repos?q="geometric IPS" OR "GeometricIPS"`: `0` repos.
- **Semantic Scholar (`HTTP 200`):**
  - `DOI:10.4230/LIPIcs.CCC.2025.15` (`0/0 next=None`) and `ARXIV:2505.10675` (`0/0 next=None`).
  - `ARXIV:1404.3820` (`200`, top 20 recent 2023–2026 citers returned, `next=20`): `2611.37552`, `2611.07972`, `2610.33938`, `2610.28928`, `2608.08760`, `2605.04544`, `PichS26`, `2601.06765`, `2509.05009`, `2507.09515`, `2506.17210`, `2506.16397`, `2505.10675`, `2504.16820`, `2502.06740`, `Khaniki24`, `2412.20114`, `2405.02232`, `2312.08163`, `BonacinaGL22` — matching `watch-2`'s full `75/75` + `12/12` `next=None` sweep and `@grochow-lit`'s 23 `.tex` scans.
- **OpenCitations v2 (`HTTP 200`):** `10.4230/LIPIcs.CCC.2025.15` = `0` (`[]`). (Cross-referenced with `@grochow-lit`: `GP18` = `28`, `FOCS14` = `35`, `Kayal09` = `16`, all resolved.)
- **OpenAlex single-work (`HTTP 200`, all `is_retracted=False`):**
  - `10.1145/3230742` / `10.1109/focs.2014.20` (`W2057952251`): `cit=95` (`2026:20, 2025:11, 2024:7, 2023:5`).
  - `10.4230/LIPIcs.CCC.2025.15` (`W4417092764`): **`cit=1` (`2026:1`)** — flagged below.
  - `10.1109/ccc.2009.37` (`W2151063470`): `cit=42` (`2026:7, 2025:2, 2023:4, 2020:2`).
- **Local corpus & databases:**
  - `tools/novelty_grep.py`: `7` lines across `3/246` files, all unrelated (`1605.02815`, `group_iso.txt`, `TR26-177`/`165`/`106`, `2507.09515`, `2605.04544`).
  - `tools/isitsolved_watch.py query`: `1404.3820` `{}`, `Geometric IPS` `5` unrelated reports, `Grochow`/`Pitassi` `0` relevant hits.
  - **HexagonMath v1 (`HTTP 200`):** `geometric IPS`, `1404.3820`, `Grochow` = `0/0/0`.
  - **Zenodo (`HTTP 200`):** `1404.3820`, `3230742`, `geometric IPS` = `0/0/0`.
  - **Figshare (`HTTP 200`):** `1404.3820` = `5` unrelated; `Geometric IPS Grochow` = `0`.
- **`search_web` (`6` queries):** `cslib.io`, `Grochow Pitassi Geometric IPS degree`, `x_i^2 - x_i Geometric IPS`, `site:toronto.edu`, `site:illinois.edu`, `2505.10675 cited` — `0` prior separations of Geometric $\mathsf{VP}$-IPS from $\mathsf{VP}$-IPS found.

## 2. Explicit Disclosures & Gaps

1. **Blocked primary PDFs (NOT bypassed):** `10.1145/3230742` (*J. ACM* 65(6), 2018 VoR) Cloudflare `403`, `ECCC TR14-052` maintenance page, Andrews 2023 UIUC thesis (`hdl.handle.net/2142/121370`) `403` (see `/tmp/audit-lit-grochow.md` §5.1). Thus exact wording changes (if any) between `1404.3820v1` `question:geometric` / `eabs.tex` L65 and *J. ACM* 2018 remain unverified directly (`Andrews 2025` confirms Appendix B Geometric IPS matches).
2. **OpenAlex `filter=cites:` HTTP `429`** (resets `~2026-12-21T04:40Z`): `W2057952251` (`GP18`/`FOCS14`, `cit=95`, `2026:20`), **`W4417092764` (`CCC 2025.15`, `cit=1`, `2026:1`)**, `W2151063470` (`Kayal 2009`, `cit=42`, `2026:7`) queued for post-reset check.
3. **CrossRef HTTP `429`** on all 4 DOIs (`watch-2` previously obtained `200`, `is-referenced-by-count: 20` on `3230742`).
4. **Unread non-OA books/proceedings PDFs:** Krajíček 2019, FKP 2019, ST21/25, IMP20, PS19, Sokolov20, Khaniki24, BIKL18, PT21, BGL23, `PichS26`, `MFCS 2024.27`, `FSTTCS 2024.18`, `CCC 2024.31` (disclosed in `watch-2` & `@grochow-lit` §5.3). `OEIS`/X skipped.

**Gate 3 status:** **`PASS`** — clear to verify and report `question:geometric` (`arXiv:1404.3820v1` `geom.tex` L20–22) as **FALSE** for $\mathsf{VP}$-IPS over all fields $\mathbb{F}$ (with Kayal 2009 / Andrews 2025 credited for §2 context and the unbounded-degree second-sentence caveat preserved).
