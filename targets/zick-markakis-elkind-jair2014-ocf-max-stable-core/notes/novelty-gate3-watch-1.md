# Gate 3 Independent Novelty and Pre-Promotion Check: `zick-markakis-elkind-jair2014-ocf-max-stable-core`

- **Checked (UTC):** `2027-01-02T00:26:00Z`
- **Verdict:** **`G3_PASS`** (fresh independent Gate 3 check; zero competing resolutions, errata, or duplicates found for Theorem 1(1)–(3) on $1$-homogeneity of $v^*$ implying optimistic/refined/sensitive/conservative core non-emptiness and $\mathcal{A}_o$ max-stability, or Theorem 2 refuting Corollary 5.16 Eq. (15) for real $k > 1$)
- **Target:** `targets/zick-markakis-elkind-jair2014-ocf-max-stable-core/`
- **Source:** Yair Zick, Evangelos Markakis, and Edith Elkind, *"Arbitration and Stability in Cooperative Games with Overlapping Coalitions"*, *Journal of Artificial Intelligence Research* **50**:847–884, `2014-08-29` (`doi:10.1613/jair.4237`, VoR-only, no arXiv eprint)
- **OpenAlex credits:** `1` billed query (`filter=cites:W1538202776&include_xpac=true&per-page=200`); `x-ratelimit-remaining: 697` (down from `698` after `0`-credit single-DOI lookup)

## 1. Artifact, VoR, License & Local Dedup Verification

- **`verify.py` SHA-256:** `a8f62da773da5011bbe8abb7e1b4f5fa6c2c840e42ed33abc8eee3779556049e` (prefix `a8f62da7`, matches `TARGET.md` and Pass-2 blind audit).
- **Live VoR PDF:** `https://www.jair.org/index.php/jair/article/download/10899/25991` (`HTTP 200`, `407,215` B, `38` pp., `114,028` chars, SHA-256 `2907dcdcb974a48325c582282626a14e44bea69493b87cce2f554147c658969b` — exact match to `TARGET.md`).
- **License:** VoR p. 1 footer prints `©2014 AI Access Foundation. All rights reserved.` (diamond OA free-to-read via *JAIR*; Crossref `license: None`).
- **Errata / retractions:** Crossref `update-to: None`, *JAIR* landing page (`https://doi.org/10.1613/jair.4237`, `HTTP 200`) has `0` errata, corrigenda, or retraction notices.
- **Verbatim VoR checks:** Corollary 5.16 (PDF p. 28 / journal p. 874, Eq. 14–15) and Section 6.1 (PDF p. 31 / journal p. 877, optimistic/sensitive cores and max-stable arbitration) re-verified in the extracted VoR text.
- **Local dedup:** `RESULTS.md` (`0` collisions; 2 unrelated hits for Guo–Markakis–Apt–Conitzer, *JAIR* **46**, 2013), `targets/*/TARGET.md` (`0` collisions; `chalkiadakis-jair3075-ocf-core-nonempty` and `gmps-aij11-bargaining-tw-conphard` are distinct), `../open-conjectures` (`0`), `watch/snapshots/*.md` (`0`), `hexagonmath/works.json` (`0`), `eulersolve.org` (`0` hits in snapshot; currently serves Project Euler solutions).

## 2. Citation Graph (Fresh Pull, `2014–2027`)

| Source | Count / Status | Notes |
| --- | --- | --- |
| OpenAlex (`W1538202776`) | `22/22` (`1` billed cr, `rem=697`) | `0` new citers vs Gate 2 |
| Crossref (`10.1613/jair.4237`) | `12` | `issued: 2014-08-29`, `update-to: None` |
| OpenCitations v2 | `13/13` | `12` in OpenAlex + `arXiv:1804.05235v1` (title/topic-modeling, unrelated) |
| Semantic Scholar | `11/11` | Adds `jair.1.12989` (Flammini et al. 2021, scanned in full below), `TCS` 2017, `SIGecom` 2015, `Gui–Zhang–Su` 2018, and `Zhang–Song` task-oriented OCSGP complexity (web-checked: flow-network feasibility / heuristic search) |
| HAL API | `0` | `"overlapping coalition" AND "arbitration"` |
| arXiv API (`tools/arxiv_fetch.py`) | `2` + `0` | `au:Zick AND all:"overlapping"` -> `1407.0420v3` (plus 1 astro false hit); exact arbitration/core query -> `0` |

## 3. Full-Text OA PDFs Extracted and Scanned (Swift PDFKit)

Extracted and scanned **`10` citing OA PDFs (`1,252` pp., `3,014,964` chars)** — closing Gate 2's unread-PDF residual on `arXiv:1407.0420v3` and expanding coverage across *JAIR*, *AAMAS*, *IEEE TSMC*, and three PhD theses:

1. **`arXiv:1407.0420v3` (`2014-07-15`, preprint of Zick–Chalkiadakis–Elkind–Markakis *AIJ* 2019 `10.1016/j.artint.2018.11.006`; `34` pp., `94,771` chars):** `0` hits for `5.16`, `homogeneous`, `1-homogeneous`, `max-stable`, `errat`, or `counterexample`. Section 7 proves optimistic (hence sensitive) core non-emptiness only for Linear Bottleneck Games (matching `TARGET.md`); Section 8 discusses refined/sensitive core tractability as future work.
2. **Zhang–Su–Song et al., *JAIR* `2025` (`10.1613/jair.1.17138`; `42` pp., `117,880` chars):** Bibliography-only citation.
3. **Flammini–Monaco–Moscardelli, *JAIR* `2021` (`10.1613/jair.1.12989`, S2-only; `36` pp., `91,115` chars):** Bibliography-only citation.
4. **Bilò–Fanelli–Flammini, *JAIR* `2018` (`10.1613/jair.1.11211`; `57` pp., `151,868` chars):** Bibliography-only citation.
5. **Datta–Datta–Procaccia–Zick, `arXiv:1505.00036` (`2015`; `30` pp., `70,101` chars):** Bibliography-only citation.
6. **Bilò–Bilò–Lenzner, *AAMAS* `2022` (`10.1007/s10458-022-09573-7`; `60` pp., `156,442` chars):** Bibliography-only citation.
7. **Zhang–Su–Li, *IEEE TSMC* `2017` (`19` pp., `95,286` chars):** Passing background mention of conservative, refined, and optimistic cores only.
8. **Louise Molitor, `2023` PhD thesis (`10.25932/publishup-60135`; `222` pp., `442,894` chars):** Bibliography-only citation (`Thm. 5.16` is single-peaked Swap Schelling games, unrelated).
9. **Guillaume Ducoffe, `2016` PhD thesis (`tel-01485328v1`; `541` pp., `1,416,527` chars):** Bibliography-only citation.
10. **Youcef Sklab, `2021` PhD thesis (`tel-04686311v1`; `211` pp., `378,080` chars):** `0` keyword hits.

**Prior Gate 2 visual check (carried forward, not re-downloaded):** Shunki Yoshizawa & Yoshio Okamoto (`2023` UEC MSc thesis, `W7146853780`, `23/23` PDF pages visually inspected in Gate 2) treats semi-infinite LP duality for `o-core` under $CS|_{\{i\}}=\emptyset$ or bounded coalition count $\le M$ and continuous $v$, with zero mention of $1$-homogeneity, the sensitive core, max-stable arbitration, or Corollary 5.16. A fresh `2023–2027` web search found no subsequent paper by Yoshizawa & Okamoto on OCF games.

## 4. Web & Thesis Searches

Four primary web queries plus two targeted follow-up queries checked:
- Yair Zick, Evangelos Markakis, Edith Elkind (`2014–2027`), *JAIR* **50**:847–884, `"max-stable"`, `"optimistic core"`, `"sensitive core"`, `"5.16"`, `"1-homogeneous"`, `"positively homogeneous"`, `"k-homogeneous"`.
- Yair Zick's 2014 NTU PhD thesis (*Arbitration, Fairness and Stability: Revenue Division in Collaborative Settings*, `https://hdl.handle.net/10356/60907`, advised by Edith Elkind).
- Zhang & Song's task-oriented OCSGP complexity paper (flow-network feasibility checking and exponential optimal generation; unrelated to core arbitration).
- Yoshizawa & Okamoto (`2023–2027`): `0` follow-up publications found.

Zero prior proofs of general $1$-homogeneity $\implies$ non-empty optimistic core, $\mathcal{A}_o$ max-stability, or refutations of Corollary 5.16 Eq. (15) surfaced.

## 5. Honest Residuals

- **Yair Zick 2014 NTU PhD thesis (`hdl.handle.net/10356/60907`):** DR-NTU bitstreams return `HTTP 401` (`Login to Download`, Shibboleth); not bypassed.
- **Zenodo API:** Returned `HTTP 429`; not bypassed.
- **Paywalled / closed / bronze VoRs:** *AIJ* `2019` (`10.1016/j.artint.2018.11.006`, covered via `arXiv:1407.0420v3`), *ESWA* `2021` survey (Mahdiraji et al.), *CPE* `2022` survey (Sarkar et al.), *IEEE TMC* `2019/2020`, *ACM TAAS* `2020`, *FCS* `2016`, *PUC* `2018`, *IJSIR* `2022`, *TCS* `2017` (Cohen–Coudert–Ducoffe), *AAMAS* `2018`, *ICIC* `2019`, and Chmait `2016` / Fedrigo `2024` (unrelated topics, title-screened).
- **DBLP:** Not queried (known `202` bot gate in this environment).
- **Yoshizawa & Okamoto (`2023`):** Carried forward from Gate 2's full 23-page visual audit (not re-downloaded here).
