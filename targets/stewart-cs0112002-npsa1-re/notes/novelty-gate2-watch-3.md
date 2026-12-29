# Gate 2 Novelty Audit — `stewart-cs0112002-npsa1-re`

- **Reviewer:** `watch-3` (independent of author `scout-1` and Gate 1 `check-3`; `watch-3` **cannot** serve Gate 3 on this target).
- **Verdict:** **`PASS`** (with honest residuals disclosed below).
- **Audit window (UTC):** `2026-12-23T01:19:57Z–01:21:30Z`.
- **Target:** Iain A. Stewart, `arXiv:cs/0112002v1` (`2001-12-03`, `FullVersionRewrite.tex:L539–541`) / *J. Logic and Computation* 19(1):217–242 (2009, `doi:10.1093/logcom/exn025`) — whether $\mathrm{NPSA}(1)$ program schemes can be recursively enumerated (**NO**, $\Pi_1^0$-complete). Distinct from sibling `stewart-cs0112002-npsb-npsa-hierarchy` (§7).

## 1. Source Verification

- **Cached `.src` (`tools/.arxiv_cache/eprint/cs_0112002.src`, SHA-256 `94b6f3c03c9c7c3f2eb9aaaeb0a91eec84897aff4de287905da3a430bcc77d49`, `FullVersionRewrite.tex` 1,843 lines):** Verified `L516–560` verbatim — `L539–541` matches `TARGET.md` exactly: *"Second, as the definition of our class of program schemes $\mbox{NPSA}(1)$ stands, we do not know whether the program schemes in this class can be recursively enumerated."* (Note `L542–550` explains the constant-free alternative, confirming the exact invariance-based `NPSA(1)` definition being settled.)

## 2. Citation Closure & Novelty Checks

- **OpenAlex single-work (`2/2`, `200 OK`):**
  - `W2078740210` (*JLC* 2009, `10.1093/logcom/exn025`): `c=3`, `counts_by_year=[]`.
  - `W1622916958` (`cs/0112002`): `c=2`, `counts_by_year=[]`.
- **Semantic Scholar (`2/2`, `200 OK`) & OpenCitations v2 (`200 OK`):** Union enumerates **3 distinct citers** (matching `OA c=3`):
  1. **Arratia & Stewart** (*Acta Inform.* 46(7):509–531, 2009, `doi:10.1007/s00236-009-0103-x`, `OA W2117746481`, `OCv2`) — deep pushdown stack program schemes (`NPSDS_s`).
  2. **Stewart** (*Fundamenta Informaticae* 91(2):411–435, 2009, `doi:10.3233/FI-2009-0050`, `S2[DOI]`) — queue schemes, recursive spectrum, and zero-one laws (`NPSQ`).
  3. **Gault & Stewart** (*Theory Comput. Syst.* 39:753–783, 2006, `S2[ARXIV]`) — infinite hierarchy in polynomial-time program schemes (`RFDPS`).
  *(Cross-checked against sibling `stewart-cs0112002-npsb-npsa-hierarchy/notes/novelty-gate2-watch-1.md` and `search_web`: none addresses recursive enumerability of `NPSA(1)`.)*
- **DataCite (closed G1 timeout with `-g`, `3/3`, `200 OK`):** `0112002` → `7` (top 5 GBIF occurrences), `exn025` → `0`, `NPSA program schemes` → `0`.
- **Zenodo (`3/3`, `200 OK`):** `"0112002"` → `5` (all Burundi/DRC ecology/governance), `"cs/0112002"` → `0`, `"NPSA" AND "program schemes"` → `0`.
- **HAL (`3/3`, `200 OK`):** `0112002` → `0`, `exn025` → `3` (all battery/electrolyte noise), `NPSA program schemes` → `0`.
- **Figshare v2 POST (`3/3`):** `0` hits across all 3 queries.
- **HexagonMath (`5/5`, `200 OK`):** `0` hits across all 5 queries (`0112002`, `exn025`, `NPSA`, `program schemes`, `Iain Stewart`).
- **Palomar (bare URL, `200 OK`, `rev=3915`):** `0` hits.
- **GitHub REST API (`7` issue + `3` repo queries, all `200 OK`):** `"cs/0112002"` → `26` (ALL 26 inspected: random hex/commit/dep-bump noise), `"0112002"` → `59` (top 5 noise), `"exn025"` → `0`, `"NPSA(1)"` → `20` (top 5 `MertGedik35/NPSA` neuro repo), `org:the-omega-institute "NPSA"` → `0`, `repo:1337isnot1337/solved-conjectures "NPSA"` → `0`, `repo:LuminaBench/solved-conjectures "NPSA"` → `0`; `repositories`: `"0112002"` `0`, `"exn025"` `0`, `program schemes arrays` `5` (all 5 inspected: clustering/R/SSS/JS/Lab05 noise).
- **`tools/arxiv_fetch.py query` (`3/3`):** `all:"0112002"` → `1` (UAV), `all:"NPSA"` → `5` (optimization/optics/stochastic assignment), `au:Stewart AND all:"program schemes"` → `1` (`cs/0112002v1` self).
- **`tools/novelty_grep.py`:** `4` false-positive lines (`eccc` base64 + `logcom/ex{u,t,r}`). Local `1337-solved-conjectures/`: `0` hits.
- **`tools/isitsolved_watch.py query --no-fail` (`5/5`):** `0112002`/`NPSA` return only `IIS-C-2416` (sibling hierarchy target); `exn025` `{}`; `Stewart`/`logic computation array` unrelated.
- **`search_web` (`4` queries):** confirmed `cs/0112002` / `exn025`, `Gault & Stewart 2006`, `Stewart FI 2009`, and invariance/constants `0`,`max` context — no prior publication settling recursive enumerability of `NPSA(1)` found. *(Note: $\Pi_1^0$-completeness of semantic invariance properties of Turing-complete formalisms is standard folklore; no prior result specifically proving this for Stewart's `NPSA(1)` was found.)*

## 3. Honest Residuals (for Gate 3)

1. **`OA filter=cites:` `HTTP 429`** until `~2026-12-23T04:40Z` (`W2078740210` `c=3` and `W1622916958` `c=2` queued, though `S2`/`OCv2` already enumerated 3 distinct citers matching `c=3`).
2. **Paywalled / Cloudflare-gated VoRs:** *JLC* 2009 (`10.1093/logcom/exn025`, `403` per sibling `notes/lit-stewart-h8.md`) and the 3 citer full texts (`Arratia–Stewart'09`, `Stewart FI'09`, `Gault–Stewart'06`).
3. **`DBLP`:** Anubis PoW gate (not bypassed).
4. **`GH` `"0112002"` / `"NPSA(1)"`:** hits 6+ on generic substring `"0112002"` (59) & `MertGedik35/NPSA` (20) not individually opened (all 26 `"cs/0112002"` hits verified noise).
