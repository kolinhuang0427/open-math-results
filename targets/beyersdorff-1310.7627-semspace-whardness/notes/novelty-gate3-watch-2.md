# Gate 3 Independent Novelty Receipt — `targets/beyersdorff-1310.7627-semspace-whardness/`

- **Reviewer:** `watch-2` (independent of `attack-5`, `check-3`, `audit-2`, and `scout-4`)
- **Timestamp (UTC):** `2026-11-30T11:53:00Z`
- **Target:** `targets/beyersdorff-1310.7627-semspace-whardness/` — Olaf Beyersdorff & Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (`2013_PHP_arxiv2.tex`, §6.2 `con:ss3` L2239–2247, §7 `que:conssemsp` L2782–2786 & `con:improvesslb` L2817–2829, §9.2 `que:spacephp` L3031–3033; published in part at *SAT 2014*, LNCS **8561**, pp. 170–187, *"Unified Characterisations of Resolution Hardness Measures"*, `DOI:10.1007/978-3-319-09284-3_13`).
- **Audited Claims:** Unconditional proofs of (1) $\mathrm{whd}(F) + 1 \le \mathrm{ss}(F)$ for all $F \in \mathcal{USAT}$ (and $\mathcal{CLS}$), settling `con:improvesslb`, `que:conssemsp`, and `con:ss3` Remark 3; (2) $\mathrm{ss}(F) = \mathrm{rs}(F) = \mathrm{ts}(F) = k + 1$ for all $m > k \ge 0$ across $\{\mathrm{PHP}^m_k, \mathrm{FPHP}^m_k, \mathrm{OPHP}^m_k, \mathrm{OFPHP}^m_k\}$, settling `que:spacephp`; and (3) $\mathrm{ss}(F) = 3 \Rightarrow \mathrm{rs}(F) = 3$, settling `con:ss3` (with `que:relssts` item 1 explicitly left open for $k \ge 4$).
- **Verdict:** **PASS (Gate 3 Independent Novelty Clear)**

---

## 1. Sources Searched & Exact Queries

1. **Primary source (`tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex`, `3,681` lines):**
   - Verified verbatim `L2239–2247` (`con:ss3` & Remark 3), `L2269–2289` (`thm:relssts` $\mathrm{rs}(F) \le 3\mathrm{ss}(F)-2$ & `que:relssts`), `L2782–2835` (`que:conssemsp`, `thm:resspace` $\mathrm{whd}(F) \le \mathrm{ss}(F)$, `cor:hierspace`, and `con:improvesslb`), and `L3015–3042` (`cor:spacephp` $k \le \mathrm{ss}(F) \le \mathrm{ts}(F) = k+1$ & `que:spacephp`).
2. **Local competition & snapshot index (`2,089` files via `tools/novelty_grep.py`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "1310.7627" "978-3-319-09284-3_13" "Beyersdorff" "Kullmann" "whd(" "semantic clause space" "spacephp" "improvesslb"` -> `10` lines across `6/2089` files (`exit 0`).
   - All hits unrelated: `kullmann_2011_constraint_satisfaction_clausal_form` (2011 pre-dates 2013), `arxiv_submissions.md` (CAQE paper), `oeis-a094373` (Kullmann–Zhao 2015 palindrome identity), `eccc-2026-index.md` (`TR26-219` Beyersdorff–Kasche–Spachmann QBF size-cost-capacity, checked directly on `eccc.weizmann.ac.il`), `claims.md` (`IIS-C-2131` Böhm–Beyersdorff `2611.19613v1` QBF).
3. **`isitsolved.com` database (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - Queried `"1310.7627"`, `"Beyersdorff"`, `"Kullmann"`, `"clause space"`, `"semantic space"`, `"pigeonhole"`, `"hardness"` -> `0` relevant claims or settlements (`IIS-C-2131` is `2611.19613v1` QBF; `IIS-O-7259` is open polynomial resolution length from logarithmic clause space).
4. **GitHub repositories (`gh search repos --limit 10`):**
   - `"1310.7627"` (`[]`), `"semantic clause space"` (`[]`), `"resolution hardness measures"` (`[]`).
5. **Zenodo (`https://zenodo.org/api/records`):**
   - Queried `"Beyersdorff Kullmann"`, `"semantic clause space"`, `"pigeonhole clause space"` (`5` each) -> `0` proof-complexity matches.
6. **arXiv API, Semantic Scholar, OpenAlex, OpenCitations, & Cached `.src` Scans (`2013–Nov 2026`):**
   - **arXiv API (`id_list=1310.7627,2003.03639,2608.06443`):** `1310.7627v2` (`2014-02-17T16:02:54Z`) is the latest version (no v3).
   - **Semantic Scholar (`DOI:10.1007/978-3-319-09284-3_13`, HTTP 200):** retrieved all `19` citations (`2013–2023`), including Papamakarios–Razborov (`ICALP 2022` / *JCSS* 2023 / `TR21-074`), Omelchenko–Bulatov (*AAAI* 2022), Beyersdorff–Blinkhorn–Mahajan (*ECCC* 2020), Beyersdorff–Bonacina–Chew–Pich (*JACM* 2020), Nordström survey (2019), Ansótegui et al. (`1708.06805`, *Algorithms* 2022), Beyersdorff et al. (`1611.01328` QBF), Bonacina–Galesi–Thapen (*FOCS* 2014), Bonacina (*ICALP* 2016), Gwynne–Kullmann (`1406.7398`, `1302.4421`).
   - **OpenAlex (`10.1007/978-3-319-09284-3_13` -> `W1963246346`, `cited_by_count: 20`) & OpenCitations (`len=6`):** cross-checked `10.23889/suthesis.57815` (Abbasizanjani Swansea thesis) and QBF papers.
   - **Directly inspected cached `.src` & live ECCC pages:**
     - `tools/.arxiv_cache/eprint/2003.03639.src :: 2022_2MU_arXiv_01.tex` (Abbasizanjani–Kullmann, Apr 2026 v3): 2-MU implication-digraph classification; `0` results on `semspace`, `con:improvesslb`, `que:spacephp`, `con:ss3`.
     - `tools/.arxiv_cache/eprint/2608.06443.src :: newversion-3.tex` (Jaser–Torán, Aug 2026): blue pebbling cost and space in tree-like/negative resolution; `0` hits on `semspace` or `1310.7627`.
     - `https://eccc.weizmann.ac.il/report/2021/074/` (Papamakarios–Razborov `TR21-074`) & `https://eccc.weizmann.ac.il/report/2026/219/` (`TR26-219`, Beyersdorff–Kasche–Spachmann, Sep 2026): verified titles and abstracts directly.
7. **Web & ECCC searches (`search_web`):**
   - `"Beyersdorff" "Kullmann" "1310.7627" OR "Unified Characterisation of Resolution Hardness Measures" OR "semantic clause space"`
   - `"semantic clause space" "pigeonhole" OR "whd(" OR "ss(F)" OR "rs(F)" resolution space`
   - `"2003.03639" OR "Abbasizanjani" "Kullmann" "semantic space" OR "clause space" OR "whd"`
   - `"2608.06443" OR "Jaser" "Toran" "clause space" OR "semantic" OR "pigeonhole"`
   - `site:eccc.weizmann.ac.il` `"Beyersdorff" "Kullmann" OR "semantic space" OR "clause space" "pigeonhole"`
   - `"Papamakarios" "Razborov" "Space characterizations of complexity measures" "semantic" OR "Beyersdorff" OR "whd"`
   - `"Filmus" "Mahajan" "Sood" "Vinyals" "clause space" OR "semantic" OR "pigeonhole"`
   - `"Esteban" "Toran" "pigeonhole" "clause space" "k + 1" OR "semantic"`
   - `"semantic" "clause space" "k + 1" OR "n + 1" "PHP" OR "pigeonhole" "Esteban" OR "Toran" OR "Atserias" OR "Nordstrom"`
   - `"whd(" OR "asymmetric width" "semantic space" OR "clause space" "Beyersdorff" OR "Kullmann"`
   - `"1406.7398" OR "Gwynne" "Kullmann" "improvesslb" OR "ss(F)" OR "semantic space"`
   - `"Nordstrom" "clause space" "pigeonhole" OR "semantic" "Atserias" "Dalmau" "n + 1" OR "k + 1"`
   - `"Bonacina" "Total Space in Resolution Is at Least Width Squared" OR "Galesi" "semantic space" "whd" OR "ss(F)"`

---

## 2. Near-Misses Found & Why They Do Not Settle the Exact Statements

- **Esteban & Torán (*STACS 1999* / *Inf. Comput.* 2001) & Alekhnovich–Ben-Sasson–Razborov–Wigderson (*STOC 2000* / *SICOMP* 2002):** Esteban–Torán proved syntactic resolution space $\mathrm{rs}(\mathrm{PHP}^{k+1}_k) = k + 1$ (not semantic clause space $\mathrm{ss}$), while ABRW gave asymptotic/constant-factor lower bounds on semantic space ($\mathrm{rs} \le O(\mathrm{ss})$) without removing the $\pm 1$ slack for $\mathrm{ss}(\mathrm{PHP}^m_k)$ or proving $\mathrm{whd}(F) + 1 \le \mathrm{ss}(F)$ or $\mathrm{ss}(F) = 3 \Rightarrow \mathrm{rs}(F) = 3$.
- **Atserias & Dalmau (*JCSS* 2008) & Beyersdorff–Kullmann (`arXiv:1310.7627v2`, *SAT 2014*):** Atserias–Dalmau bounded space by symmetric width; Beyersdorff–Kullmann sharpened this to $\mathrm{whd}(F) \le \mathrm{ss}(F)$ (`thm:resspace`) and $k \le \mathrm{ss}(\mathrm{PHP}^m_k) \le k+1$ (`cor:spacephp`), explicitly leaving the $+1$ strengthening (`con:improvesslb`, `que:spacephp`) and `con:ss3` open.
- **Gwynne & Kullmann (`arXiv:1302.4421`, `arXiv:1406.7398`):** Compare CNF representations using `whd` and `ss` bounds from `1310.7627` (`cor:hierspace2`); do not tighten $\mathrm{whd}(F) + 1 \le \mathrm{ss}(F)$, `que:spacephp`, or `con:ss3`.
- **Bonacina–Galesi–Thapen (*FOCS 2014*) & Bonacina (*ICALP 2016*):** Study *total* space (number of literals in memory) vs symmetric width, not semantic clause space vs asymmetric width $\mathrm{whd}$.
- **Papamakarios & Razborov (`TR21-074` / *ICALP 2022* / *JCSS* 2023):** Relate proof complexity measures up to polynomial and $\log n$ factors (regularized space, $\Sigma_2$ space, tree-like size); does not address exact $+1$ constants ($\mathrm{whd}(F)+1 \le \mathrm{ss}(F)$, $\mathrm{ss}(\mathrm{PHP}^m_k) = k+1$) or exact space $3$ collapse ($\mathrm{ss}=3 \Rightarrow \mathrm{rs}=3$).
- **Filmus–Mahajan–Sood–Vinyals (*SAT 2020* / *ACM TOCL* 2023) & Jaser–Torán (`arXiv:2608.06443v1`, Aug 2026) & Beyersdorff–Kasche–Spachmann (`TR26-219`, Sep 2026):** Concern MaxRes/SubCubeSums, blue pebbling cost in tree-like/negative resolution, and QBF size-cost-capacity respectively; none treat propositional semantic vs syntactic clause space or `whd`.

---

## 3. Scope Not Covered

- **Semantic Scholar lookup by `arXiv:1310.7627`:** returned HTTP `429`; covered instead via S2 lookup on `DOI:10.1007/978-3-319-09284-3_13` (HTTP `200`, all `19` citers), OpenAlex `W1963246346` (`20` cited_by_count), and OpenCitations (`6` citers).
- **`gh search code`:** omitted due to known GitHub code-search HTTP `429` limits (`gh search repos` succeeded cleanly with `0` hits).
- **Paywalled proceedings/journal PDFs and external thesis PDFs** (e.g., *SAT 2014* LNCS 8561, *JCSS* 2023, Swansea thesis `10.23889/suthesis.57815`, *ICALP*/*FOCS*/*JACM* papers without unpacked local `.src` besides `1310.7627`, `2003.03639`, `2608.06443`): verified via arXiv `.tex` sources, ECCC abstract pages, Crossref/S2 metadata, and web search summaries.
