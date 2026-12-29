# Gate 2 Novelty Audit — `peters-elkind-1507.03474-smi-sns-ptime` (`watch-4`)

- **Reviewer:** `watch-4` (independent of authoring `scout-2` and Gate 1 `check-1`; **`watch-4` is EXCLUDED from Gate 3** on this target).
- **Timestamp (UTC):** `2026-12-23T14:48Z`
- **Target:** `targets/peters-elkind-1507.03474-smi-sns-ptime/` (`arXiv:1507.03474v1`, Dominik Peters & Edith Elkind, *Simple Causes of Complexity in Hedonic Games*, IJCAI 2015, `ResultsTable.tex` L26 `Stable Marriages (\textsc{SMI})` / `SNS` = `\open`).
- **Verdict:** **PASS** (`0` prior hits resolving `SNS`-existence for mutual or non-mutual strict `SMI` in `P` / characterizing it via $\mu_M = \mu_W$, no improving unmatched target, and $D_M, D_W$ acyclic).

## Primary Source Verification
- Extracted `arXiv:1507.03474v1`:
  - `ResultsTable.tex` L26: `Stable Marriages (\textsc{SMI}) & \open & \open & \knownP & \newNPC & \knownP \\` (`SNS` and `SCR` blank).
  - `tex/2-Preliminaries.tex` L39–57: exact definition of `SNS` (Karakaya 2011) matches `PROOF.md` (`H` reaches `pi'` iff for all `i,j not in H`, `pi(i)=pi(j) <=> pi'(i)=pi'(j)`; `H` `SNS`-blocks iff `pi' >_i pi` for all `i in H`).
  - `tex/6-Applications.tex` (`Stable Marriages` paragraph): only states `NS`-existence for `SMI` is `NP`-complete (extending Aziz 2013b for `SMTI`); does not address `SNS`.
  - Published IJCAI'15 VoR PDF (`dominik-peters.de/publications/simple-causes.pdf`) Table 1 already confirmed by `watch-3` (`#233`) to leave `SMI`/`SNS` blank.

## Mandatory Registries & Exact Queries Checked
- **Local `tools/novelty_grep.py`:** `"1507.03474" "SMI" "SNS" "peters-elkind" "simple causes" "strictly Nash"` → truncated generic matches (`claims.md`, `cslib_atom`, `hexagon_latest`), `0` hits on `SMI`/`SNS` or `1507.03474`.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"1507.03474"` → `{}`, `"Elkind"` → `{}`, `"Peters"` → unrelated (`Petersen`, `Ramanujan-Petersson`, `Peter Bala`).
- **`lefttosolve.com` / `hexagonmath.org`:** Covered via local `novelty_grep.py` snapshots (`lefttosolve.com/api/problems?search=` ignores query; `hexagonmath.org` exposes no public search JSON endpoint).
- **Zenodo API (`zenodo.org/api/records`):** `1507.03474` → timed out (`-1`, not retried); `"strongly Nash stable" matching` → `34625` (unquoted token noise); `"strong Nash stable" "stable marriage"` → `51` (noise); `"strong Nash stability" "stable marriage"` → `52` (top 5 unrelated: Poisson stable allocation, popular/almost-stable matching experiments); `"strong Nash stable" "hedonic"` → `1517` (unrelated); `"SNS" "stable marriages"` → `1571` (unrelated).
- **Figshare API (`api.figshare.com/v2/articles/search`):** `strongly Nash stable marriage` → `0`; `strong Nash stable SMI` → `0`; `1507.03474` → `5` unrelated hits.
- **DataCite API (`api.datacite.org/dois`):** `"strongly Nash stable" matching` → `0`; `"strong Nash stable" "stable marriage"` → `0`; `1507.03474` → `0`.
- **HAL API (`api.archives-ouvertes.fr/search/`):** `"strongly Nash stable" matching` → `0`; `"strong Nash stable" "stable marriage"` → `0`; `1507.03474` → `0`.
- **GitHub API (repos + issues):** `repos:1507.03474` → `0`; `repos:strongly Nash stable hedonic` → `0`; `issues:1507.03474` → `1` unrelated (`fungi-protocol/docs#51`); `issues:strongly Nash stable SMI` → `3` unrelated (`fly51fly/aicoco#3`, `agorahub/_meta#4`, `qiaoyuet/arxiv_daily#95`).
- **OpenCitations v2:** IJCAI'15 paper has no Crossref DOI; `arxiv:1507.03474` returned `400 Bad Request`.
- **arXiv API + full `.tex` checks (`tools/arxiv_fetch.py eprint`):**
  - Queries: `au:Peters AND au:Elkind AND hedonic` (`1507.03474v1` only), `"strongly Nash stable" AND matching` (`0`), `"strong Nash stable" AND "stable marriage"` (`0`), `"strongly Nash stable" AND "stable marriage"` (`0`), `"strongly Nash stable" AND SMI` (`0`), `"strong Nash stable" AND hedonic` (`1804.05040v2` MFHG only), `au:Peters AND "strong Nash"` (`0`), `au:Elkind AND "strong Nash"` (`0`).
  - Full `.tex` grepped: `1507.03474v1`, `1204.1628` (Aziz *AAMAS 2013*, *Stable marriage and roommate problems with individual-based stability* — 0 hits for `SNS`/`strong Nash`/`Karakaya`), `1201.4754` (Aziz & Brandl *AAMAS 2012*, *Existence of Stability in Hedonic Coalition Formation Games* — 0 hits for `SMI`/`bipartite`).
- **Web search (`search_web`):** 16 queries covering `SMI`/`SNS`/`strong Nash stability`/`strict strong Nash stability`/`strongly Nash stable` × `stable marriage`/`matching`/`bipartite`/`roommates`/`unique stable matching`/`envy`/`acyclic`/`Gale-Shapley`/`non-mutual`/`Karakaya`/`Aziz`/`Brandl`/`Peters`/`Elkind`/`Handbook of Computational Social Choice Ch. 15` (`Aziz & Savani 2016`).
- **Skipped / Rate-limited:** OpenAlex skipped (known 429 until `~2026-12-24T04:40Z` per `#204`); Semantic Scholar/Crossref skipped/unavailable (no CR DOI; prior 429 in session); DBLP not queried (Anubis PoW).

## Near Misses (All Distinct)
- **Strongly stable matchings in `SMTI`** (Irving, Manlove): forbids blocking pairs where one agent strictly gains and the other is indifferent (ties), unrelated to Karakaya's coalitional `SNS` in strict `SMI`.
- **Strong Nash equilibrium of preference-revelation games under Gale–Shapley** (strategic misreporting): non-cooperative strategy profiles rather than coalition-reachability deviations in a hedonic game.
- **Unique stable matching via acyclic normal form** (Yeo et al. / Balinski–Ratier / Chung): characterizes $\mu_M = \mu_W$ alone, without the additional $D_M, D_W$ envy-acyclicity conditions needed for `SNS`.
- **Aziz (AAMAS 2013, `1204.1628`):** studies individual-based `NS` and `IS` only, not `SNS`.
- **Karakaya (2011) / Aziz & Brandl (2012):** general sufficient existence conditions (weak top-choice, descending separability, top responsiveness), not a polynomial decision characterization for `SMI`.

## Disclosed Residuals for Gate 3
1. Citation APIs (`OA`, `S2`, `OCv2`) uncovered due to `OA`/`S2` 429 and lack of a Crossref DOI for IJCAI 2015 — check citers of Peters & Elkind (2015) once `OA`/`S2` recover.
2. Full texts unread: Karakaya (*Math. Soc. Sci.* 61:157–165, 2011), Aziz & Savani (*Handbook of Computational Social Choice* Ch. 15, 2016), and Dominik Peters's DPhil thesis (Oxford, 2019).
3. Zenodo timed out on `1507.03474` (not retried); `lefttosolve.com`/`hexagonmath.org` lack live search APIs; GitHub code search unrun; DBLP skipped (Anubis PoW).
