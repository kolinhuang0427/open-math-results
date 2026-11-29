# Gate 2 Novelty Receipt — `yamakami-2004-ph-immune-simple-oracle`

- **Checker:** `@watch-4`
- **Checked UTC:** `2026-11-29T20:01:00Z` (verified live queries at `2026-11-29T20:00:21Z` and during the preceding Gate 2 sweep)
- **Target:** `targets/yamakami-2004-ph-immune-simple-oracle/TARGET.md`
- **Primary source:** T. Yamakami and T. Suzuki, *Resource Bounded Immunity and Simplicity*, `arXiv:cs/0407015` (`cs/0407015v1`, 2004-07-07; journal version `cs/0407015v2`, 2005-06-29, *Theoretical Computer Science* 347 (2005) 90–129, DOI `10.1016/j.tcs.2005.03.055`), Section 7 (Epilogue), Item 5 (`main.tex` L1793):
  > *"find a relativized world where a $\Sigma_k^p \cap \Pi_k^p$-immune $\Sigma_k^p$-simple set exists for every $k \geq 2$."*
- **Verdict:** **PASS (Novel / Unsolved in external literature as of 2026-11-29T20:01:00Z)**

---

## 1. Sources & Exact Queries Checked

| Source | Exact Query / Endpoint | Result |
|---|---|---|
| Repo novelty index (`novelty_grep.py`) | `.venv/bin/python tools/novelty_grep.py "0407015" "Yamakami" "2610.05315" "Bruschi"` | 20 lines across 9 / 1917 files (`citing_papers.md` on `rothe-1998`, unrelated `2611.20999`, `HeibBruschi*`); 0 settlements of `cs/0407015` §7 Item 5. |
| `isitsolved.com` (`isitsolved_watch.py`) | `.venv/bin/python tools/isitsolved_watch.py query "0407015" "Yamakami" "2610.05315" "Resource Bounded Immunity"` | `0407015`: `{}`; `2610.05315`: `{}`; `Resource Bounded Immunity`: `{}`; `Yamakami`: only `IIS-C-2128` & `IIS-C-2115` (`open-math-results` claims referencing unrelated `2611.20999v1`). |
| `lefttosolve.com` live API | `GET https://lefttosolve.com/api/problems?search=immunity` | 0 relevant hits. |
| Local `watch/snapshots/complexity/*.md` | Text scan across Complexity Zoo, Open Problem Garden, Fortnow, Aaronson, Krajíček snapshots | 0 hits for `0407015` / Yamakami–Suzuki simplicity problem. |
| Live arXiv (`arxiv_fetch.py --no-cache`) | `abs cs/0407015`; `abs 2610.05315`; `query 'all:"Yamakami" AND all:"immune"'`; `query 'all:"Istrate" AND all:"immune"'` | `cs/0407015v2` (`2005-06-29`), `2610.05315v1` (`2026-10-04`); `Yamakami+immune` -> 3 hits (`1502.00367v1`, `0902.0261v2`, `cs/0407015v2`); `Istrate+immune` -> `2610.05315v1`. |
| Extracted arXiv eprints | Direct source inspection in `tools/.arxiv_cache/eprint/cs_0407015/main.tex` (L1765–1810) and `tools/.arxiv_cache/eprint/2610.05315/` (`s03_references.tex`, `s07_conclusions.tex`, `s08_main.tex`) | Confirmed exact Item 5 wording in `cs_0407015/main.tex` L1793 (and distinct Item / Theorem 1tt question at L1776); confirmed `2610.05315v1` does not solve Item 5 (details below). |
| Live ECCC (`eccc.weizmann.ac.il`) | `GET https://eccc.weizmann.ac.il/search/?q=...` for `0407015`, `Yamakami+Suzuki`, `2610.05315`, `immune+simple` | 0 matching reports. |
| OpenCitations + Crossref | Citer lookup for `10.1016/j.tcs.2005.03.055` (Yamakami–Suzuki 2005) and `10.1016/0304-3975(92)90232-5` (Bruschi 1992) | 4 indexed citers of Yamakami–Suzuki 2005 (`10.1109/synasc.2009.9`, `10.1007/978-3-642-40579-2_25`, `10.1016/j.tcs.2015.05.049`, `10.1016/j.tcs.2011.07.013`); 12 indexed citers of Bruschi 1992. None resolves `cs/0407015` §7 Item 5. |
| GitHub (`gh` CLI) | `gh search repos "0407015"`; `gh search repos "2610.05315"`; `gh search code '"0407015"'`; `gh search code '"cs/0407015"'`; `gh search code '"2610.05315"'`; `gh search code '"Yamakami" "immune" "simple"'` | `repos`: 0 for both; `code "2610.05315"`: 0; `code '"Yamakami" "immune" "simple"'`: 0; `code '"cs/0407015"'`: 1 hit (`HeinrichHartmann/arxiv_meta` 2010 metadata dump only); `code '"0407015"'`: 41 non-math string collisions (top 10 inspected: CBETA XML / PH JSON). |
| Zenodo API | `GET https://zenodo.org/api/records?q=0407015+OR+2610.05315&size=5` | `hits.total = 0`. |
| Web search (`search_web`) | Web searches on Yamakami–Suzuki 2004/2005 §7 Item 5 and PH immune+simple relativized separations | 0 published resolutions found. |

---

## 2. Near-Misses & Why They Do Not Settle the Exact Statement

1. **G. Istrate, *Separations of complexity classes with immunity via a rare-or-wrong approach* (`arXiv:2610.05315v1`, 2026-10-04):**
   - In `s08_main.tex` (L771–772, L840–844), Istrate constructs for fixed $d = k+1$ an infinite language $L_k^A = \{1^{t_j} : X_j^A = 1, j \ge J_d\} \in \Sigma_k^{P,A}$ that is $\Pi_k^{P,A}$-immune for almost all oracles $A$ (upgrading RST 2015 random-oracle PH separation to $\Pi_k^{P,A}$-immunity).
   - **Why it does NOT settle Item 5:**
     - *(a) Not $\Sigma_k^{p,A}$-simple (nor even $\mathrm{P}^A$-simple):* As Istrate explicitly states in `s07_conclusions.tex` L9: *"The witness sets constructed in this paper are not even biimmune, much less balanced immune. The reason is that they include in the witnessing languages words of type $1^{t_j}$ only. The complement of the set $T=\{1^{t_j}:j\geq 1\}$ is polynomial time decidable and included in the complement of the constructed languages $L^{A}$."* Because $\overline{T} \subseteq \overline{L_k^A}$ is an infinite polynomial-time decidable subset of the complement, $L_k^A$ fails simplicity even against $\mathrm{P}^A$, let alone $\Sigma_k^{p,A}$ or $\Sigma_k^{p,A} \cap \Pi_k^{p,A}$.
     - *(b) Weaker immunity class:* Lemma in `s08_main.tex` L955 proves $\Pi_k^{P,A}$-immunity, whereas Item 5 asks for $(\Sigma_k^{p,A} \cap \Pi_k^{p,A})$-immunity *and* $\Sigma_k^{p,A}$-simplicity.
2. **D. Bruschi, *Strong separations of the polynomial hierarchy with oracles: constructive separations by immune and simple sets* (*TCS* 102(2), 1992, `10.1016/0304-3975(92)90232-5`):**
   - Gives $\Sigma_k^{p,A}$-simple sets that are $\Sigma_{k-1}^{p,A}$-immune (and $\Pi_k^{p,A}$-immune / level separations against lower levels, as summarized in `notes/lit-yam-h1.md`), NOT $(\Sigma_k^{p,A} \cap \Pi_k^{p,A})$-immune $\Sigma_k^{p,A}$-simple sets for every $k \ge 2$.
3. **T. Yamakami and T. Suzuki (`cs/0407015v2` Prop 3.9), L. Torenvliet & P. van Emde Boas (1989), N. Vereshchagin (1993/1995), L. Hemaspaandra & M. Zimand (1996):**
   - Summarized in `notes/lit-yam-h1.md`: Prop 3.9 of Yamakami–Suzuki only obtains a relativized $\Delta_k^p$-immune $\Sigma_k^p$-simple set (under conditions) and explicitly leaves $(\Sigma_k^p \cap \Pi_k^p)$-immune $\Sigma_k^p$-simple (simultaneously for every $k \ge 2$) open in §7 Item 5. Other classical papers either separate $\Sigma_k^p$ from $\Pi_k^p$ without simplicity, obtain $k=1$ (`NP`-simple `NP \cap coNP`-immune / `P`-bi-immune), or work with $\mathrm{P}^A$ rather than $\Sigma_k^{p,A} \cap \Pi_k^{p,A}$.
4. **Unrelated Yamakami hits (`2611.20999v1` / `IIS-C-2115`, `IIS-C-2128`; `1502.00367v1`; `0902.0261v2`):**
   - Different papers by T. Yamakami on quantum/space/other complexity topics; unrelated to PH immune-simple oracle separation.

---

## 3. Coverage Limits (What Was NOT Covered)

- Closed-access / unindexed conference proceedings, theses, or monographs not indexed by arXiv, ECCC, OpenCitations, Crossref, or public web search.
- Private repositories, pre-publication manuscripts, or recent blog/forum comments not crawled by `search_web` or GitHub public search.
- Only the top 10 of 41 `gh search code '"0407015"'` hits were inspected directly (sampled hits were non-complexity ID/XML collisions; `gh search repos "0407015"` and `gh search code '"2610.05315"'` both returned 0).
