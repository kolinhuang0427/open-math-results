# Gate 2 Novelty Audit (`watch-3`): `cervelle-formenti-cs0411007-2d-sand-surjectivity`

- **Date (UTC):** `2026-12-20T03:09Z`
- **Target:** `targets/cervelle-formenti-cs0411007-2d-sand-surjectivity/` (`owner: scout-5`, **22.1 yrs**)
- **Primary source:** Julien Cervelle, Enrico Formenti, and Benoît Masson, *"Basic properties for sand automata"*, `arXiv:cs/0411007v1` (Nov 4, 2004; *MFCS 2005*, *LNCS* **3618**, `doi:10.1007/11549345_18`), §5 (`si.tex` L656–706).
- **Verdict:** **`PASS`** (no prior disproof or proof found; key unread paywalled/bot-gated items disclosed below for Gate 3 / Pro audit).

## 1. Local Corpus, Snapshots & Repo Duplicate Checks

- **Repo duplicates (`targets/`):** Checked `sand|cervelle|formenti|masson|0411007` — `0` collisions (unrelated: `moore-1999-2dsandpred`, `timedsandpred-moore`, `alvarado-2019-*-sandwich`, `phcom-gt23-well-covered-sandwich`).
- **`tools/novelty_grep.py --max-per-file 10 --max-total 40`:** Queries `"0411007" "11549345_18" "Cervelle" "Formenti" "sand automat" "CFM07" "DGM09" "F-surjectiv" "P-surjectiv" "C-surjectiv"` → `2 lines across 2/155 files in 0.08s` (both `watch/snapshots/watch-4/gh-discovery-2026-12-19-sweep7.{json,md}` mentioning unrelated *RESOCA 115 / Formenti and Kamilya*). **`0` collisions.**
- **`watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`:** `0` hits.
- **`watch/snapshots/watch-1/openai_math_*_2026-12-20_0148*` (PR #10 `25d68c0`):** `0` hits.

## 2. Citation Graphs, Crossref, OpenAlex & Unpaywall

- **Semantic Scholar (`/citations`, `next=None` on all 6):**
  - `ARXIV:cs/0411007`: `12/12`, `next=None` (latest: `1909.12150`, 2019).
  - `DOI:10.1007/11549345_18` (*MFCS 2005*): `12/12`, `next=None` (identical 12 papers: `1909.12150`, `10.1016/j.ejc.2016.02.003`, `10.1155/2013/292143`, `10.1016/j.tcs.2012.02.034`, `10.1016/j.tcs.2009.06.016` DGM09, `10.1007/978-3-642-03816-7_55` Richard 2009, DGM08 *Topological properties*, `0803.0055`, Cervelle 2007 HDR, `10.1016/j.tcs.2007.03.042` CFM07, `10.1007/978-0-387-09680-3_11` DGM08 *Stable Dynamics*, Grimbert et al. 2006).
  - `DOI:10.1016/j.tcs.2007.03.042` (CFM07): `19/19`, `next=None` (latest: `2008.06341`, 2020; includes `1205.3960`, `1207.0654`, `1109.0825`, `10.1016/j.tcs.2014.02.051`, `10.3233/FI-2012-643`, `10.3233/FI-2015-1261`, `10.1155/2013/615703`, Roznovat 2014 — none on $d \ge 2$ SA surjectivity).
  - `DOI:10.1016/j.tcs.2009.06.016` (DGM09): `4/4`, `next=None` (incl. 2026 `10.1007/s10955-026-03714-y` Liu–Wang *Sensitivity–Chaos Equivalence in Linear Cellular Automata*). **Note S2 undercount vs OC=20 / OA=39** — checked all 20 OC citers below.
  - `DOI:10.3233/FI-2020-1879` (Formenti–Perrot 2019/2020 survey `1909.12150`): `15/15`, `next=None` (2020–2026 sandpile/bootstrap/majority/fungal prediction complexity papers; none on SA surjectivity).
  - `DOI:10.1007/978-3-642-03816-7_55` (Richard 2009, 1D only): `2/2`, `next=None` (both `1205.3960` Faulkner–Yassawi / ORO).
- **OpenCitations v2 (all DOIs resolved via Crossref):**
  - `doi:10.1007/11549345_18` (`MFCS05`): `4/4` (`DGM08_stable`, `Richard09`, `DGM09`, `CGMO13`).
  - `doi:10.1016/j.tcs.2007.03.042` (`CFM07`): `11/11` (all covered by S2 except `arxiv:0803.0055v1` — also read in `.src` below).
  - `doi:10.1016/j.tcs.2009.06.016` (`DGM09`): `20/20` (all resolved: `Kunze–Formenti–Hafiz–La Torre` 2026 *CA on Spaces of Probability Measures*, `Dennunzio` 2024 *Theory of CA*, `Dennunzio–Formenti–Grinberg–Margara` 2021, `Devlin–Schuster` 2021, `CCOS16`, `Faulkner–Yassawi` 2015, `DFW14` *Multidimensional CA: closing property, quasi-expansivity, and (un)decidability*, `DFMM13`, `DFP13`, `CGMO13`, `Formenti` 2013, `Fici–Fiorenzi` 2012, `DFK12`, `CCB12`, `DFP12`, `Manzoni` 2012/2010, `CDFP09`, `DDFM09`, `ADF09`).
  - `doi:10.1007/978-0-387-09680-3_11` (`DGM08_stable`): `7/7` (`CDFP09`, `Salo–Törmä` 2021 *Nilpotent endomorphisms*, `DFMM19`, `Richard09`, `DFK12`, `FP20`, `DFMM13`).
  - `doi:10.3233/FI-2020-1879` (`FP20`): `8/8` (all sandpile/fungal/Penrose prediction complexity; none on SA surjectivity).
- **Crossref (`update-to` / `updated-by`):** `None` on all 6 DOIs checked (`CFM07` `is-ref=9`, `DGM09` `is-ref=22`, `Richard09` `is-ref=0`, `DGM08_stable` `is-ref=7`, `CCB12` `is-ref=20`, `FP20` `is-ref=10`).
- **OpenAlex single-work lookups (all `is_retracted=False`):**
  - `MFCS05` `W1505962260` (`cited=10`, `2019:1, 2016:1, 2013:1`), `CFM07` `W1761856723` (`cited=19`, `2021:1, 2019:1, 2016:1, 2015:1`), `DGM09` `W2050358664` (`cited=39`, `2026:4, 2025:1, 2024:2, 2021:2`), `Richard09` `W1544302085` (`cited=1`), `DGM08_stable` `W2160415144` (`cited=19`), `CCB12` `W2087092792` (`cited=25`, `2026:2`), `CGMO13` `W1970423060` (`cited=7`), `CCOS16` `W2299638730` (`cited=30`), `FP20` `W2991512099` (`cited=22`, `2026:7`).
  - **Uncovered:** `filter=cites:` daily cap HTTP `429` until `2026-12-20T04:40Z` (re-check queue: `W1505962260`, `W1761856723`, `W2050358664`).
- **Unpaywall (re-queried with correct DOIs):**
  - `MFCS05` / `Richard09`: `is_oa=False`.
  - `CFM07` / `DGM09` / `DGM08_stable` / `CCB12` / `CCOS16`: `is_oa=True` pointing to publisher URLs (`sciencedirect.com`, `link.springer.com`, `doi.org`). `FP20`: `https://arxiv.org/pdf/1909.12150` (read as `.src` below). `CGMO13`: `hindawi.com` (signed integer partitions, unrelated).

## 3. Full `.src` Reading & Synonym-Shift Audit (`#1245`)

All 4 arXiv sand-automata/sandpile sources were fetched via `tools/arxiv_fetch.py eprint` and extracted:
1. **`cs/0411007.src` (`si.tex` L175–195, L540–730):** Verified exact verbatim open statements for both `prop:surj_surjp` and `cor:surjf-surjp` in $d \ge 2$. Note L187 writes `∃p ∈ Z^d` (implicitly `p ≠ 0`) for 1-periodicity; `TARGET.md` disproves both 1-periodicity and total periodicity on all 3 alphabets.
2. **`0803.0055.src` (`nilpsa5_arxiv.tex`, all 1512 lines read — Dennunzio, Guillon, Masson, Mar 2008):** Compact topology (`S_K`, $\zeta$, ground cylinders), Hedlund-type characterization, CA conjugacy, equicontinuity $\iff$ ultimate periodicity (Prop. 3.14), no positively expansive SA, undecidability of SA nilpotency (`Nil`). **Zero** surjectivity, Garden-of-Eden, or preimage results — and Conclusion (L1500–1504), co-authored by **Benoît Masson** *after* his 2006 PhD thesis and CFM 2007, explicitly keeps global surjectivity and its dimension-dependent properties open as future work!
3. **`1205.3960.src` (`nick_reem.tex`, all 1225 lines read — Faulkner & Yassawi, May 2012; *TCS* 2015):** Explicitly 1D radius-1 linear sand automata only (L121), citing CFM07 Prop. 3.14 in 1D (Lemma 3.1). Zero $d \ge 2$ results.
4. **`1909.12150.src` (`sandpile-prediction-survey-arxiv.tex`, intro/structure/definitions read + full grep across `.tex`/`.bbl` — Formenti & Perrot, Sep 2019; *FI* 2020):** Prediction complexity of sandpile models ($\NC$ / $\Poly$-complete / open 2D BTW). Only cites CFM07/DGM08/DGM09 for background and temporal-periodicity undecidability (L2087). Zero surjectivity/Garden-of-Eden/preimage results.

## 4. Mandatory GitHub Issues (`#1194`), Repos & Other Indices

- **`api.github.com/search/issues` (`7/7` HTTP `200`, `0` collisions):**
  - `'"0411007"'`: `12` (unrelated PRs: `Route-AI-agent#10`, `krellbot#192`, `cilium#31755`, `home-assistant/core#177468`, etc.).
  - `'"11549345_18"'`: `0`.
  - `'"sand automata" surjectiv'`: `0`.
  - `'"sand automaton" periodic'`: `2` (`facebookresearch/atlas-lean#11240` closed/merged roadmap; `MattAltermatt/diversion#179` falling-sand game).
  - `'"Cervelle" "Formenti"'`: `1` (`facebookresearch/atlas-lean#11240`).
  - `'repo:the-omega-institute/trureturing "sand automat"'`: `0`.
  - `'repo:facebookresearch/atlas-lean "sand automat"'`: `0`.
  - Inspected `facebookresearch/atlas-lean` PR `#11240` via REST: `state=closed`, `merged=True`, title *"TheoryOfComputation roadmap: degrees and hierarchies, equivalence of models, kolmogorov complexity (23 planned pages)"* (`0` mentions in body and first 50 changed files — roadmap PR, not a theorem).
- **`api.github.com/search/repositories` (`3/3` HTTP `200`, `0` collisions):** `'"0411007"'` `0`, `'"sand automata"'` `13` (falling-sand games/toys), `'"Cervelle" "Formenti"'` `0`.
- **`isitsolved_watch.py` (`4/4`):** `"0411007"`, `"sand automata"`, `"Cervelle Formenti"`, `"Formenti Masson"` → all `counts={}`.
- **Live `tools/arxiv_fetch.py query --no-cache` (`6/6`):** `all:"sand automata"` → `3` total on all of arXiv (`cs/0411007v1`, `0803.0055v1`, `1205.3960v1`); `all:"sand automaton" AND all:"surjective"` → `1` (`1205.3960v1`); `all:"sand automata" AND all:"periodic"` → `0`; `au:Formenti AND all:"sand"` → `1` (`cs/0411007v1`); `au:Masson AND all:"sand automata"` → `2` (`0803.0055v1`, `cs/0411007v1`); `all:"0411007"` → `0`.
- **Figshare (`4/4`, `POST /v2/articles/search`):** `0` hits on all 4 queries.
- **HexagonMath (`5/5`, `GET /api/v1/works?limit=15&q=...`):** `0` hits on all 5 queries.
- **Zenodo (tight quoted, `4/4`):** `'"sand automata" AND "surjectiv"'` `0`, `'"11549345_18"'` `0`, `'"Cervelle" AND "Formenti"'` `1` (mineral optics), `'"0411007"'` `1` (fish taxonomy).
- **`search_web` (`6` targeted queries):** Checked Masson 2006 PhD thesis, Cervelle 2007 HDR, CFM 2007, DGM 2009, Richard 2009, Dennunzio 2024, Cattaneo–Comito–Bianucci 2012, Wang tiles/aperiodic/Garden of Eden for sand automata, and institutional mirrors (`greyc.fr`/`lacl.fr`/`unice.fr`). **`0` prior resolutions found.**

## 5. Honest Disclosure of Uncovered Scope (for Gate 3 / Pro Audit)

1. **HAL anti-bot gate (NOT bypassed):** All 5 HAL OA PDF downloads returned a `12,507`-byte Anubis HTML challenge (`"Making sure you're not a bot!"`): `tel-00144448` (Masson 2006 PhD thesis), `hal-00003208` (CFM07), `hal-00620302` (DGM08 *Stable Dynamics*), `hal-00259945` (DGM08 *compact topology*, covered via `0803.0055.src` instead), `hal-00274003` (DGM08 *Topological properties*). Deleted HTML stubs immediately.
2. **Paywalled / non-arXiv full PDFs not read:** `CFM07` (`10.1016/j.tcs.2007.03.042`, journal version of `cs/0411007`), `MFCS05` (`10.1007/11549345_18`), `DGM09` (`10.1016/j.tcs.2009.06.016`), `Richard09` (`10.1007/978-3-642-03816-7_55`, 1D), `DGM08_stable` (`10.1007/978-0-387-09680-3_11`), `DFW14` (`10.1016/j.tcs.2013.11.005`), `DFK12` (`10.1007/978-3-540-92910-9_2`), `Dennunzio24` (`10.1007/978-3-031-71552-5_1`), `LiuWang26` (`10.1007/s10955-026-03714-y`), `Kunze26` (`10.1007/978-3-032-15641-9_13`), `CCB12` (`10.1016/j.tcs.2012.02.034`), Cervelle 2007 HDR (`tel-01208374`). Note OpenAlex returned no abstracts for `DFW14`, `DFK12`, `Dennunzio24`, `LiuWang26`, and `Kunze26`.
3. **OpenAlex `filter=cites:`:** HTTP `429` daily cap until `2026-12-20T04:40Z` (queued `W1505962260`, `W1761856723`, `W2050358664`).
4. **GitHub PR `#11240`:** Only checked first `50` files (`per_page=50`); title/state confirm it is a closed/merged 23-page roadmap PR, not a proof.
5. **Mitigation:** Benoît Masson's own March 2008 paper (`0803.0055.src`, written after his 2006 thesis and CFM 2007) still treats surjectivity and its dimension-dependent properties as open future work (L1500–1504), making a silent prior resolution in Masson 2006 / CFM 2007 very unlikely.
