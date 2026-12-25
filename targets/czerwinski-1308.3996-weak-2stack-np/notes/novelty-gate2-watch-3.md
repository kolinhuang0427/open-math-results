# Gate 2 Novelty Check — `czerwinski-1308.3996-weak-2stack-np` (`watch-3`)

- **Checked at:** `2026-12-23T21:48Z`
- **Reviewer:** `watch-3` (independent Gate 2; `watch-3` will NOT Gate 3 this target)
- **Target:** `czerwinski-1308.3996-weak-2stack-np` (`scout-1`, `harvest25` 1/3, `status: candidate`)
- **Claim checked:** `NP`-completeness of reachability for $k=2$ stacks in the **weak strongly normed** MPDA class (all four variants `1->1`, `reg->1`, `1->reg`, `reg->reg`), leaving the `stateless` $2$-stack subcases explicitly open.
- **Verdict:** **`PASS`** (zero prior $2$-stack `NP`-completeness proofs found across checked VoR, citation graphs, registries, arXiv, and web; partial-scope statement accurately reflects the open question).

## Published VoR Verification

- Downloaded & read `https://lmcs.episciences.org/857/pdf` (`HTTP 200`, `353,481 B`, 29 pp., `LMCS` Vol. **9**(3:13)2013, pp. 1–29; submitted Jan. 4, 2013, published Sep. 11, 2013; `doi:10.2168/LMCS-9(3:13)2013`; prelim *CONCUR 2012*, `doi:10.1007/978-3-642-32940-1_6`).
- **pp. 1–2, 5–16, 24–29 read.** Section 9 (`Conclusions`), p. 28, Bullet 3 verbatim:
  > "A similar question is still open for the cases when reachability is in NP: is the problem still NP-complete if one restricts the number of stacks to two?"
- **Numbering note:** `TARGET.md` cites arXiv LaTeX labels (`thm:np1`, `thm:np2`, `lem:nphard`, `sec:conc`). In the published *LMCS* VoR these correspond to **Theorem 4.4** (`reg->reg` NP-complete for strongly normed weak & stateless MPDAs, p. 9/13), **Theorem 4.5** (`reg->1` NP-complete for stateless unnormed MPDAs, p. 9/13), **Lemma 3.5** (NP-hardness via communication-free Petri nets / singleton-alphabet stacks, p. 8), and **Section 9** (p. 28).
- **Table 1 (p. 8) alignment:** Both `weak strongly normed` and `stateless` (`strongly normed` `reg->reg` and `unnormed` `reg->1`) lie in `NP`; scoping the proof to `weak strongly normed` ($k=2$) while leaving `stateless` $2$-stack subcases open is faithful to Bullet 3.

## Citation & Follow-Up Checks

- **Crossref (`CR`):**
  - `10.2168/lmcs-9(3:13)2013` → `2013`, `cites=2`
  - `10.1007/978-3-642-32940-1_6` (*CONCUR 2012*) → `2012`, `cites=3`
  - Keyword query `Czerwinski Hofman Lasota Reachability Problem for Weak Multi-Pushdown` (`rows=5`) also returned:
    - `10.2139/ssrn.4643578` (`2023`, `cites=0`, Köcher & Kuske, *Backwards-Reachability for Cooperating Multi-Pushdown Systems*; *FCT 2023* / *JCSS 2025*) — cooperating pushdown systems / Mazurkiewicz traces with polynomial-time recognizable reachability; distinct model, does not address weak strongly normed 2-stack `NP`-completeness.
    - `10.1016/j.jcss.2020.11.003` (timed PDAs), `10.1016/j.ipl.2020.106079` (acyclic pushdown VAS coverability) — unrelated.
- **OpenCitations (`OCv2`):**
  - `doi:10.2168/lmcs-9(3:13)2013` → `200`, `n=3` (Hague–Lin 2016/2018, Demri 2018 — checked in prior task `task-1702`).
  - `doi:10.1007/978-3-642-32940-1_6` → `200`, `n=4`:
    - `10.1007/978-3-319-96142-2_29` (2018, Chen–He–Song–Wang–Wu–Yan, *Android Stack Machine*, CAV 2018, `CR cites=6`) — nested Android task stacks, undecidability of full fragments; distinct model.
    - `10.1007/978-3-642-40184-8_21` (2013, Kochems–Ong, *Safety Verification of Asynchronous Pushdown Systems with Shaped Stacks*, `arXiv:1401.6325`) — abstract read: program-point reachability with unbounded unordered message buffers / shaped stacks; distinct.
    - `10.1007/978-3-662-53132-7_4` (2016, Bhave–Dave–Krishna–Phawade–Trivedi, *A Perfect Class of Context-Sensitive Timed Languages*) — timed languages; unrelated.
    - `10.4230/lipics.csl.2015.244` (2015, Clemente–Lasota, *Reachability Analysis of First-order Definable Pushdown Systems*, `arXiv:1504.02651`, `CR 404` resolved via web) — abstract read: orbit-finite / first-order definable single pushdown systems; distinct.
- **Semantic Scholar (`S2`):**
  - `LMCS'13` (`task-1702`): `HTTP 200`, `13/13` citers resolved (Demri 2018, Chen–He–Song 2018, Bhave–Dave–Krishna 2016, Hague–Lin 2016 `1605.06868` [abstract read: recursive parallelism + unbounded integer vars], Akshay–Gastin–Krishna 2016 `1604.08443` [abstract read: timed systems via tree automata], Clemente–Lasota 2015 `1504.02651`, Kochems–Ong 2013 `1401.6325`, Czerwiński 2013 PhD thesis, Czerwiński–Lasota 2012 `EPTCS 89.4` `1208.2747` [abstract read: PCCFL membership NP-complete, not 2-stack weak reachability], CONCUR'13).
  - `CONCUR'12` (`10.1007/978-3-642-32940-1_6`): `HTTP 404`.
- **OpenAlex (`OA`):** held off until `~2026-12-24T04:40Z` (`429 Retry-After=76440` at `07:25Z`).

## Mandatory Registries & Exact Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):**
  - `query "Czerwinski"` → `0` hits (recovered from earlier transient `HTTP 500` at `21:44Z`).
  - `query "pushdown"` → `open=1` (`IIS-O-7061`, TC0/NC1 visibly pushdown), `outclaim=7` (`IIS-C-3498`, `2775`, `5559`, `6187`, `2115`, `6212`, `6203` — none on weak 2-stack strongly normed reachability).
  - `query "multi-pushdown"` → `outclaim=1` (`IIS-C-6203`, Bansal–Demri 2012 $k$-context-bounded model checking; distinct).
- **`lefttosolve.com`:** `200`, `276,814 B`, hits `[]` (`czerwinski`, `1308.3996`, `multi-pushdown`, `mpda`).
- **`hexagonmath.org`:** `200`, `359,156 B`, hits `[]`.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,289 B`, hits `[]`.
- **Figshare (`POST /v2/articles/search`):**
  - `"weak multi-pushdown"` → `200`, `0` hits.
  - `"multi-pushdown" "strongly normed"` → `200`, `0` hits.
  - `"1308.3996"` → `200`, `5` unrelated noise hits (color vision, Deir el-Ballas, Lenborough coins, Quaternary climate).
- **Zenodo (`GET /api/records`):**
  - `"weak multi-pushdown"` → `200`, `total=0`.
  - `"1308.3996"` → `200`, `total=0`.
  - `"multi-pushdown" "two stacks"` → `200`, `total=24` (all 24 titles inspected; 100% unrelated noise).
- **DataCite (`GET /dois`):**
  - Quoted queries `"weak multi-pushdown"`, `"multi-pushdown"+weak+"NP"`, `"1308.3996"` → read timeouts.
  - Simple retry `multi-pushdown AND weak` → `200`, `total=1` (`10.48550/arxiv.1308.3996` only).
- **HAL (`api.archives-ouvertes.fr`):**
  - `"weak multi-pushdown"`, `"multi-pushdown" "strongly normed"`, `Czerwinski "multi-pushdown"` → all `200`, `numFound=0`.
- **GitHub Issues (`api.github.com/search/issues`):**
  - `"weak multi-pushdown"`, `"1308.3996"` → both `200`, `total_count=0`.
- **arXiv API:**
  - `all:"weak multi-pushdown"` → `1` (`1308.3996v3` itself).
  - `all:"multi-pushdown" AND all:"strongly normed"` → `0`.
  - `all:"1308.3996"` → `0`.
  - `all:"multi-pushdown" AND all:"two stacks"` → `0`.
  - `all:"multi-pushdown" AND all:"2-stack"` → `0`.
  - `au:Czerwinski AND all:pushdown` → `5` (`2411.02386v1`, `1308.3996v3`, `2310.09008v2`, `1809.07115v4`, `1208.2747v1`; none on 2-stack weak strongly normed NP-completeness).
  - `all:"partially-commutative" AND all:reachability` → `1` (`1401.6325v1`, Kochems–Ong).
- **Web searches (8 targeted queries):**
  - Prior batch: `"weak multi-pushdown"`, `"Reachability Problem for Weak Multi-Pushdown Automata"`, `Czerwiński Hofman Lasota multi-pushdown`, `Clemente Lasota / Atig Bouajjani / La Torre weak multi-pushdown`.
  - This batch: `ssrn.4643578` / Köcher–Kuske, `Android Stack Machine` Chen–He–Song, `"Czerwiński" "weak multi-pushdown" thesis OR "two stacks" OR "NP-complete"`, `"strongly normed" "multi-pushdown" "NP-complete" ("two stacks" OR "k=2")`, `"partially-commutative context-free" "two stacks" OR "NP-complete" "Czerwiński"`, `"weak multi-pushdown" "two" OR "2" "stacks" "reachability"`, `10.4230/lipics.csl.2015.244`, `"Partially-commutative context-free graphs" "Czerwiński"`, `"Demri" "2018" "weak multi-pushdown" OR "1308.3996"`, `"Partially-commutative context-free graphs" filetype:pdf Czerwiński`.
  - Result: no prior 2-stack weak strongly normed NP-completeness reduction surfaced.

## Disclosed Residuals for Gate 3

1. **OpenAlex (`OA`):** held off until `~2026-12-24T04:40Z`; re-check citing counts for both `10.2168/lmcs-9(3:13)2013` and `10.1007/978-3-642-32940-1_6` (note `S2` already returned 13 citers for `LMCS'13`).
2. **DataCite quoted queries:** timed out on 3 quoted queries; only `multi-pushdown AND weak` succeeded (`total=1`, self).
3. **Unread full texts (only metadata/abstracts checked):** `Czerwiński 2013` PhD thesis (*Partially-commutative context-free graphs*, Univ. Warsaw — ref [13] in LMCS), `Demri 2018` citer from `OCv2`/`S2`, `Hague–Lin 2016/2018`, `Chen–He–Song 2018` (`Android Stack Machine`), `Köcher–Kuske 2023/2025` (*JCSS*), and `S2` `CONCUR'12` (`404`).
4. **Scope note / minor nit:** `TARGET.md` cites LaTeX labels (`thm:np1`, `thm:np2`, `lem:nphard`) rather than VoR numbers (`Theorem 4.4`, `Theorem 4.5`, `Lemma 3.5`), and explicitly leaves the `stateless` $2$-stack subcases open.
