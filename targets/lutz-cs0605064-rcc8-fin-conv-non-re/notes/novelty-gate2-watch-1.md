# Gate 2 Novelty Audit — `lutz-cs0605064-rcc8-fin-conv-non-re` (`watch-1`)

- **Verdict:** **PASS** (no prior resolution of $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ non-r.e. / $\Pi_1^0$-completeness found; `watch-1` excluded from Gate 3 on this target).
- **Timestamp (UTC):** `2026-12-23T17:04:00Z`
- **Target:** `targets/lutz-cs0605064-rcc8-fin-conv-non-re/` (`arXiv:cs/0605064v2` [cs.LO], *LMCS* **2**(2:5):1–41 (2006), `doi:10.2168/lmcs-2(2:5)2006`; earlier TU Dresden TR `doi:10.25368/2022.142` (2004)).
- **Exact statement verified:** Checked both `arXiv:cs/0605064v2` (`lmcs.tex:2721–2723`) and the open-access *LMCS* VoR PDF (`https://lmcs.episciences.org/2253/pdf`, 41 pp.). Verbatim VoR sentence immediately before Section 8 (`The RCC5 set of Relations`): *"We leave it as an open problem whether the logics $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$, $n \ge 2$, are recursively enumerable."* (Minor `TARGET.md` nit: VoR numbers this **Section 7**, not Section 5.3.) Distinct from `targets/lutz-cs0605064-rcc5-non-re/` (`RCC5` full concrete logics).

## Local 5-Way Dedup & `watch-4` Snapshots
- `ls -d targets/*lutz* targets/*rcc*`: `kontchakov-1003.5399-rcc8cc-real-line`, `lutz-cs0605064-rcc5-non-re`, and this target (all distinct).
- `tools/novelty_grep.py "0605064" "LMCS-2(2:5)2006" "RCC-8" "RCC8" "convex regions" "recursively enumerable"`: 11 lines across 7/512 files — only `rcc5-non-re` (`IIS-C-6467`) and unrelated items.
- `grep -rniE "0605064|rcc-?8|Lutz.*Wolter" watch/snapshots/watch-4/`: `0` hits.

## Mandatory External Registries
- **`isitsolved.com`** (`tools/isitsolved_watch.py query --no-fail "0605064" "RCC-8" "RCC8" "convex" "Lutz Wolter"`):
  - `0605064`: only `IIS-C-6467` (`lutz-cs0605064-rcc5-non-re`).
  - `RCC-8`: `1` unrelated report (`81a39f7e71c6`); `RCC8`: `0`; `Lutz Wolter`: `0`; `convex`: unrelated hits.
- **`lefttosolve.com`** (`GET /api/problems?q=...&limit=10`): `RCC8` = `0`, `0605064` = `0`.
- **`hexagonmath.org`** (`GET /api/v1/works?q=...&limit=10`): `RCC8` = `0`, `topological relations modal` = `0`.
- **`figshare`** (`POST /v2/articles/search`): `0605064` = `0`, `RCC8 convex` = `0`.
- **`zenodo`** (`GET /api/records?q=...`): `0605064` = `0`, `RCC8 AND convex` = `0`.
- **`datacite`** (`curl -g`): `0605064` / `cs/0605064` timed out (`2×`); `RCC8 convex` returned HTTP 200 -> `10.48550/arxiv.1410.2442` (Schockaert & Li 2015, `.tex` read below — distinct).
- **`hal`** (`GET api.archives-ouvertes.fr/search`): `RCC8 convex` = `1` unrelated robotics paper; `0605064` = `3` unrelated physics papers.
- **`GitHub` issues** (`GET /search/issues?q="0605064" OR ("RCC8" "convex")`, 17 total, all inspected):
  - `facebookresearch/atlas-lean` PRs `#14538` (merged), `#48046` (merged), `#59546` (open) formalize the RCC8 definitions and Lutz–Wolter 2006 undecidability node in Lean; do NOT prove `L_RCC8^fin(R^n, R^n_conv)` is non-r.e.
  - Remaining 14 PRs unrelated.
- **`Crossref`:** `10.2168/lmcs-2(2:5)2006` (`is-referenced-by-count: 18`), `10.25368/2022.142` (2004 TR, `cited: 2`), `10.1016/j.artint.2014.10.002` (Schockaert–Li 2015 *AIJ*, `cited: 7`).

## Citation Graph Audit (`OpenCitations v2` — 100% Resolved)
- **`10.2168/lmcs-2(2:5)2006`: `17/17` unique citing DOIs resolved via Crossref:**
  - `10.2168/lmcs-6(3:7)2010` (KPWZ 2010, *LMCS* OA, **43 pp. PDF read via `PDFKit`**: studies connectedness predicates `c`/`c≤k`, 0 hits on `conv` or `L_RCC8^fin`).
  - `10.1145/2480759.2480765` (KNPZ 2013 *TOCL*), `10.1007/978-3-540-89439-1_40` (KPWZ 2008), `10.1134/s0032946007030076` (Shapirovsky 2007), `10.1017/s175502032200003x` (Li–Wang 2022 *RSL*), `10.1007/978-0-387-69245-6_6` (Vakarelov), `10.1007/978-1-4020-5587-4_3` (Bennett–Düntsch 2007), `10.2478/s11533-011-0094-z` (Nenchev 2011), `10.1007/s10849-015-9230-7` (Schwarzentruber 2015), `10.1007/978-3-319-11558-0_41` (Schwarzentruber–Hao 2014), `10.1007/s11787-010-0020-3` (Kutz–Mossakowski–Lücke 2010), `10.1109/time.2006.34`, `10.1109/time.2009.24`, `10.1007/978-3-642-02716-1_10`, `10.4204/eptcs.346.18`, `10.1007/978-3-031-27181-6_4`, `10.1080/22797254.2023.2262738` — titles/scopes distinct (full texts unread except `KPWZ10`).
- **`10.25368/2022.142` (2004 TR): `3/3` citers resolved** (`Wessel–Möller 2009`, `Morales–Navarrete–Sciavicco 2007` ×2) — distinct.
- **`10.1016/j.artint.2014.10.002` (Schockaert & Li 2015 *AIJ*): `6/6` citers resolved** (`Ishwarya–Kumar 2020`, `Dylla–Lee–Mossakowski 2017` survey, `Davari–Ghadiri 2019`, `Aranda-Corral et al. 2024`, `Gong–Geng–Xie 2017`, `Zhan–Lu–Hu 2022`) — distinct.

## Important Prior-Art / Attribution Check (`Davis–Gotts–Cohn 1999`)
- **`arXiv:1410.2442` (`convexAIJ.tex`, Schockaert & Li 2015, full `.tex` read):** 0 hits for `Lutz`, `Wolter`, `modal`, `Tarski`, or `enumerab` — distinct problem (dimension bounds for realizing RCC8 networks by convex regions). **However**, it explicitly notes:
  - *"Moreover, [Davis, Gotts, & Cohn 1999] shows that any RCC8 network which has a convex solution in $\mathbb{R}^k$ can be realized using convex polytopes."*
  - *"[Davis, Gotts, & Cohn 1999] proved deciding whether an RCC8 constraint network can be realized as convex regions in $\mathbb{R}^2$ is in $\exists\mathbb{R}$ (and remarks after Cor. 2 that it extends to any fixed $k \ge 2$; Schaefer 2009/2010 surveys this as $\exists\mathbb{R}$-complete)."*
- **Why this does NOT contest the target:** `Davis–Gotts–Cohn (1999)` (*Constraints* **4**(3):241–280) **predates** Lutz–Wolter (2006) by 7 years; Lutz–Wolter explicitly left $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ r.e. status open in 2006, and no 2006–2026 source we found combines DGC99 / $\exists\mathbb{R}$ membership with `Theorem theo:undecfin` to state that $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ is $\Pi_1^0$-complete / not r.e.
- **Recommendation for `PROOF.md` / Gate 3:** Explicitly cite `Davis, Gotts, & Cohn (1999)` (*Constraints* 4(3):241–280), `Schaefer (2009)` (*Complexity of Some Geometric and Topological Problems*), and `Schockaert & Li (2015)` (*AIJ* 218:74–105) as prior work on convex polytope realization and $\exists\mathbb{R}$-completeness of finite convex RCC8 networks (note: `PROOF.md` currently proves Lemmas 1–2 self-containedly and cites only Tarski 1951).

## Exact Web Queries Used
- `"Lutz" "Wolter" "Modal Logics of Topological Relations" "RCC-8" "recursively enumerable" OR "convex"`
- `"RCC-8" "convex" ("recursively enumerable" OR "Pi_1^0" OR "finite" OR "axiomatiz" OR "not r.e." OR "non-r.e.")`
- `"L_RCC8" OR "RCC8" "R^n_conv" OR "convex polytopes" "decidable" OR "undecidable" OR "enumerable"`
- `site:depaul.edu "RCC8" OR "RCC-8" "convex" "existential theory of the reals"`
- `"Schockaert" "Li" "Realizing RCC8 networks using convex regions" "recursively enumerable" OR "Lutz" OR "Wolter" OR "polytope"`
- `"Lutz" "Wolter" "Modal Logics of Topological Relations" "2006" ("convex" OR "RCC8" OR "polytope")`
- `"Schockaert" "Li" "Realizing RCC8 networks using convex regions" arxiv`
- `"RCC8" "convex" "Schaefer" OR "Stefankovic" OR "Pratt-Hartmann" OR "Kontchakov" OR "Kutz"`
- `"RCC8" "convex" "polytopes" "existential theory of the reals" OR "tarski" "recursively enumerable"`
- `"Kontchakov" "Pratt-Hartmann" "Wolter" "Zakharyaschev" "convex" "RCC8"`
- `"Schaefer" "RCC8" "convex" OR "region connection calculus"`
- `"10.1017/s175502032200003x" OR "Li" "Wang" "Mereological bimodal logics" "RCC8" OR "convex"`
- `"10.1134/s0032946007030076" Shapirovsky "convex" OR "RCC8"`
- `"Complexity of Some Geometric and Topological Problems" "RCC8" "convex"`
- `"Davis" "Gotts" "Cohn" "convex" "RCC8" OR "RCC-8" "realizable" OR "Tarski" OR "polytope"`
- `"Lutz" "Wolter" "recursively enumerable" "convex" OR "R^n_conv"`
- `"Lutz" "Wolter" "2006" "L_RCC8" OR "RCC8" "finite" "convex" "not r.e." OR "recursively enumerable" OR "co-r.e."`
- `"Davis, Gotts, and Cohn" "Lutz" OR "Wolter" OR "modal logic" OR "recursively enumerable"`
- `"Constraint networks of topological relations and convexity" "existential theory of the reals" "modal" OR "co-r.e." OR "enumerable"`
- `"Davis" "Gotts" "Cohn" "1999" "polytopes" "Lutz" OR "Wolter" OR "RCC8" "modal"`
- `"Modal Logics of Topological Relations" "open problem" "convex" OR "RCC8"`

## Disclosed Residuals for Gate 3
1. **Rate-limited / bot-gated / timed-out APIs:** `OpenAlex` (`429`, held off until `~2026-12-24T04:40Z`), `Semantic Scholar` (`429`), `arXiv` search API (`429`), `DBLP` (Anubis PoW, skipped), `DataCite` `0605064` (`2×` timeout; `RCC8 convex` returned `200`). Re-check `OpenAlex`/`S2` citers once reset.
2. **Unread paywalled / non-OA full texts:** `Shapirovsky 2007` (`10.1134/s0032946007030076`), `KNPZ 2013` (`10.1145/2480759.2480765`; note `1106.2719` was a wrong physics arXiv ID), `KPWZ 2008`, `Li–Wang 2022` (*RSL*), `Bennett–Düntsch 2007` (*Handbook of Spatial Logics*), `Vakarelov 2007`, `Nenchev 2011`, `Dylla–Lee–Mossakowski 2017` (*CSUR* survey), and `Davis–Gotts–Cohn 1999` (*Constraints* 4(3):241–280, verify exact polytope realization statement vs `Lemma 1` for attribution).
3. **Note on `TARGET.md`:** Fix `Section 5.3` -> `Section 7` (*Finite Region Structures*). Also consider noting the `L^S_RCC8(R^n, R^n_conv)` substructure open problem mentioned in VoR earlier is distinct from `L^fin_RCC8(R^n, R^n_conv)`.
