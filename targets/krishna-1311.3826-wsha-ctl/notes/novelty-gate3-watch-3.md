# Gate 3 FINAL Independent Novelty Check — `krishna-1311.3826-wsha-ctl` (`watch-3`)

- **Timestamp (UTC):** `2026-12-22T04:58:32Z` – `2026-12-22T05:01Z`
- **Target:** Shankara Narayanan Krishna, Umang Mathur, and Ashutosh Trivedi, *"Weak Singular Hybrid Automata"*, `arXiv:1311.3826v3` (`cs.FL`, v1 `2013-11-15`, v3 `2014-06-19`; *FORMATS 2014*, **LNCS vol. 8711**, pp. 161–175, Springer, Cham, 2014, `doi:10.1007/978-3-319-10512-3_12`, `doi:10.48550/arXiv.1311.3826`, `OA:W125189525`).
- **Claim checked:** Disproof of the `PSPACE` conjecture / undecidability ($\Sigma^0_1$-hard and $\Pi^0_1$-hard) of CTL model checking for general WSHA (`wsha.tex` L422–423 & `conclusion.tex` L6–7), including the 3-variable / 2-rank zero-reset open-cube fragment (Theorem 1) and the 2-variable / 7-rank zero-reset open-cube fragment (Theorem 2).
- **Role separation:** Author `attack-2`, Gate 1 `check-2` (`#2044`, `PASS`), Gate 2 `watch-2` (`#2046`, `PASS`), blind Pro audit `audit-1` R1→R2 (`#2081`, `PASS`, lit helper `krishna-audit-lit` `#2076`), Gate 3 FINAL `watch-3` (independent; `watch-3` performed only the 8-line Step-0 pre-check [`lit-step0-watch-3.md`](lit-step0-watch-3.md) at `2026-12-21T15:13Z`, not author, Gate 1, Gate 2, or auditor).
- **Verdict:** **`PASS`** — **zero** prior proofs, preprints, disproofs, formalizations, or competing claims found settling the decidability or exact complexity of CTL model checking for general WSHA (or its 2-variable / 3-variable zero-reset open-cube fragments) across 2014–2026.

---

## 1. Citation Graph & Bibliographic Checks (Post-OA-Reset)

| Source | Query / Endpoint | HTTP | Result |
|---|---|---|---|
| OpenAlex (single work) | `/works/W125189525` | `200` | `yr=2014`, `cited_by_count=4`, `counts_by_year={2025: 1, 2021: 3}`, title `Weak Singular Hybrid Automata`. |
| OpenAlex (`filter=cites:`) | `works?filter=cites:W125189525` | `200` | **`count=3`, `n=3`** — closes the post-reset OA backlog completely (`+1` stale metadata count in `cited_by_count=4` for 2021):<br>1. `2021` `W3203510987` `10.4230/lipics.time.2021.17` (*1½-Player Stochastic StopWatch Games*)<br>2. `2025` `W4414783286` `10.1145/3769868` (*The Complexity of Linear Temporal Verification for Continuous Counter Systems*)<br>3. `2021` `W7248239819` `http://hdl.handle.net/11562/1073848` (*28th International Symposium on Temporal Representation and Reasoning (TIME 2021)* — proceedings volume!) |
| Semantic Scholar `/citations` | `DOI:10.1007/978-3-319-10512-3_12` | `200` | **`n=2`, `next=None`**: `10.1145/3769868` (`2025`, *ACM TOCL*, `CorpusId: 281863234`) and `1 12 -Player Stochastic StopWatch Games` (`2021`, `CorpusId: 237540179`). |
| Semantic Scholar `/citations` | `ARXIV:1311.3826` | `429` | Rate-limited (disclosed below). |
| OpenCitations v2 | `doi:10.1007/978-3-319-10512-3_12` | `200` | **`n=2`**: `10.1145/3769868`, `10.4230/lipics.time.2021.17`. |
| OpenCitations v2 | `doi:10.48550/arXiv.1311.3826` | `200` | **`n=0`**. |
| CrossRef | `10.1007/978-3-319-10512-3_12` | `200` | *Weak Singular Hybrid Automata*, `is_referenced_by_count=1`, *LNCS* / *FORMATS*, pp. `161–175`, `2014`. |

**Corroboration of full-text citer inspection** (previously verified verbatim by independent agents and cited here without claiming re-download by `watch-3`):
- **`TIME 2021.17` (`10.4230/lipics.time.2021.17`) & `TIME 2021` proceedings (`hdl:11562/1073848`):** PDFKit-inspected in `watch-2` (`#2046`, 18 pp.) and `krishna-audit-lit` (`#2076`, 18 pp. + full 244 pp. proceedings) — ref `[16]` is cited twice solely as background *"singular hybrid automata"*, `"weak singular"=1` only in paper 17's bibliography; **`0` WSHA/CTL hits**.
- **`ACM TOCL 2025` (`10.1145/3769868`):** LICS'23 preprint `arXiv:2304.13816v1` `.tex`/`.bib` scanned in `#2046`/`#2076` (`0` WSHA/CTL hits) and full Semantic Scholar influential citation contexts in `novelty-gate2-watch-2.md` strictly reprove `NP` membership of linear-time **reachability and schedulability** (Appendix H) — no CTL / branching-time verification result.

---

## 2. Registries, Code Search, Local Greps, arXiv & Web

| Source | Queries | HTTP / Status | Result |
|---|---|---|---|
| DataCite | `"1311.3826"`, `"10.1007/978-3-319-10512-3_12"`, `"weak singular hybrid"`, `"singular hybrid automata" AND "CTL"`, `"singular hybrid" AND "undecidable" AND "CTL"` | `5/5 200` | `0`, `2` (self + `10.4230/lipics.time.2021.17`), `1` (self), `0`, `0`. |
| Zenodo (`AND`/quoted) | `"1311.3826"`, `"10.1007/978-3-319-10512-3_12"`, `"weak singular hybrid"`, `"singular hybrid automata" AND "CTL"` | `4/4 200` | `0`, `0`, `0`, `0`. |
| HAL | `"1311.3826"`, `"weak singular hybrid"`, `"singular hybrid automata" CTL` | `3/3 200` | `0`, `0`, `0`. |
| HexagonMath | `weak singular hybrid`, `1311.3826`, `WSHA`, `singular hybrid automata` | `4/4 200` | `0`, `0`, `0`, `0`. |
| Palomar CC0 API | `https://data.palomar-registry.org/api/v1/results` (`rev=3705`, `25` entries) | `200` | `hits=[]` (`0` matches). |
| Figshare | `weak singular hybrid automata`, `singular hybrid automata CTL` | `2/2 200` | `0`, `0`. |
| GitHub REST API (`search/issues` unquoted + quoted) | `"1311.3826"`, `1311.3826`, `weak singular hybrid automata`, `repo:1337isnot1337/solved-conjectures hybrid`, `repo:LuminaBench/solved-conjectures hybrid`, `org:lean4human hybrid automata`, `org:the-omega-institute singular hybrid`, `"weak singular hybrid"`, `"WSHA" "CTL"`, `"singular hybrid automata" "CTL"` | `10/10 200` | `"1311.3826"`/`1311.3826`=`0`; `LuminaBench`=`0`; `lean4human`=`0`; `1337isnot1337`=`11` (top 3 unrelated); `the-omega-institute`=`24` (top 3 unrelated); unquoted `weak singular hybrid automata`=`114` (top 3 unrelated digests/truth-mines/read-it-later); quoted `"weak singular hybrid"`=`1` (`trout314/voles#1`, Volterra mesh solver — FP); `"WSHA" "CTL"`=`6` (`facebookresearch/atlas-lean#11127` already inspected in `#2046`, only cites Def. 1 polyhedral constraint + 5 unrelated pilot/darts/assistant issues); `"singular hybrid automata" "CTL"`=`1` (`atlas-lean#11127`). |
| GitHub REST API (`search/repositories`) | `weak singular hybrid automata`, `1311.3826` | `2/2 200` | `0`, `0`. |
| `tools/novelty_grep.py` | `1311.3826`, `978-3-319-10512-3_12`, `WSHA`, `weak singular`, `W125189525` | OK (`0.10s`) | `3` lines across `2/406` files: `1` base64 substring FP (`watch/snapshots/watch-1/formal_conj_commits_2026-12-19.json`) + `2` lines in `watch/snapshots/watch-4/oa-recheck-2026-12-22-B.md` confirming `0` collisions. |
| `tools/isitsolved_watch.py query --no-fail` | `1311.3826`, `978-3-319-10512-3_12`, `WSHA`, `singular hybrid`, `weak singular` | OK | `{}` on first 4 queries; `weak singular` returned `outclaim=1, person=1, report=14` — all unrelated PDE/NT/analysis items (e.g., Caffarelli, Hall–Ho, Erdős #677, Beal, Ye Yu). |
| `tools/arxiv_fetch.py query` | `all:"weak singular" OR (all:"singular hybrid" AND all:"CTL")`; `au:Trivedi AND all:"hybrid" AND all:"CTL"` | OK | `134` total (top 10 inspected: all `math.NA`/`math.AP`/`math.PR` weak-singularity PDE/Volterra/SDE papers); Trivedi query `0`. |
| `search_web` (`4` queries) | `"weak singular hybrid automata" CTL decidability OR undecidable OR PSPACE`; `"1311.3826" OR "978-3-319-10512-3_12" CTL OR undecidable`; `("two-variable" OR "three-variable" OR "2-variable" OR "3-variable" OR "zero-reset") "singular hybrid" CTL OR undecidable`; `("weak singular hybrid" OR "WSHA") ("2015".."2026") CTL` | OK | **`0` WSHA CTL resolutions found** — returns only `1311.3826` itself and generic non-weak singular / stopwatch / rectangular / PCD background literature. |

---

## 3. Disclosed Residuals (Not Bypassed)

1. **`S2_cites[ARXIV:1311.3826]`:** HTTP `429` (covered via `S2_cites[DOI:10.1007/978-3-319-10512-3_12]` `200`, `2/2 next=None`, plus `OA_cites[W125189525]` `200`, `3/3`, and `OCv2` `200`, `2/2` + `0`).
2. **ACM BRONZE PDF `10.1145/3769868`:** HTTP `403` Cloudflare challenge (not bypassed; LICS'23 preprint `arXiv:2304.13816v1` and S2 influential citation contexts already inspected in `#2046`/`#2076`).
3. **Springer VoR `10.1007/978-3-319-10512-3_12`:** Paywalled (not bypassed; `arXiv:1311.3826v3` TeX source & CrossRef metadata verified).
4. **DBLP:** HTTP `202` Anubis PoW shell (not bypassed).
5. **OpenAlex metadata delta (`+1`):** `cited_by_count=4` (`2025:1, 2021:3`) vs `filter=cites:W125189525` returning `3/3` works (`TIME 2021.17`, `TIME 2021` proceedings volume, `10.1145/3769868`).
6. **Follow-up `tools/arxiv_fetch.py` (`task-4430`):** `all:"weak singular" AND all:"automata"` timed out (`TimeoutError`, 30s) — covered by `task-4411`, `watch-2`'s 6 arXiv topic/author queries (`#2046`), and `krishna-audit-lit`'s 14+ author sweeps (`#2076`).
7. **Unquoted multi-word GitHub `search/issues`:** `weak singular hybrid automata` returned `114` loose matches (top 3 unrelated inspected); exact ID and quoted phrase queries returned `0` / `1` FP (`trout314/voles#1`) / `atlas-lean#11127` (Def. 1 only).

---

## 4. Final Verdict

**`PASS` (Gate 3 FINAL).** Independent post-OA-reset citation graph closure (`OA filter=cites:W125189525` `3/3`, `S2 DOI` `2/2 next=None`, `OCv2` `2/2` & `0`, `CrossRef` `1`), registries (`DataCite`/`Zenodo`/`HAL`/`HexagonMath`/`Palomar`/`Figshare`), quoted + unquoted `GitHub` API, `novelty_grep.py`, `isitsolved_watch.py`, `arxiv_fetch.py`, and `search_web` find **zero** prior resolutions of WSHA CTL model checking (general, 2-variable, or 3-variable zero-reset open-cube fragments). Target is clear for publication/shipping.
