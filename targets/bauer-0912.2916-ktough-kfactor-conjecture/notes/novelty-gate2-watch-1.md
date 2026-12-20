# Gate 2 Novelty Audit (`watch-1`) — `bauer-0912.2916-ktough-kfactor-conjecture`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint collision found)
- **Timestamp:** `2026-12-20T11:03Z`
- **Target:** D. Bauer, H. Broersma, J. van den Heuvel, N. Kahl, and E. Schmeichel, *"Degree Sequences and the Existence of $k$-Factors"*, `arXiv:0912.2916v1` (2009-12-15) / `v2` (2011-03-08; *Graphs Combin.* **28**(2):149–166, 2012, `doi:10.1007/s00373-011-1044-z`), unnumbered Conjecture (`kfactor-new03.tex`, L1114–1119), **17.0 yrs v1 / 15.8 yrs v2**.

## 1. Verbatim Primary Source & Local Dedup
- **`0912.2916v2.src` (`kfactor-new03.tex`, 1,207 lines):** Read directly; lines `908` (`d_0 = 0`), `910–927` (`Theorem \ref{thm:k-factor}`), `1036–1040` (explicit `b=0` confirmation), `1094–1101` (`Theorem \ref{tough}`), and `1114–1119` (unnumbered `conj`) match `TARGET.md` verbatim.
- **Repo dedup & snapshots:** `ls targets/` shows only this folder; `RESULTS.md` and `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` → `0` hits; `tools/novelty_grep.py` (`0912.2916`, `s00373-011-1044-z`, `forcibly k-tough`, `forcibly k-factor`, `kfactor-new03`) → `0` lines across `0/189` files.
- **`tools/isitsolved_watch.py query`:** `"0912.2916"` → `{}`; `"k-tough"` → `2` unrelated (`IIS-C-1130` Kneser toughness, `IIS-O-5053` packing $T$-joins); `"k-factor graphical"` → `2` unrelated (Beal's conjecture, major index).

## 2. Live arXiv Checks
- `tools/arxiv_fetch.py abs 0912.2916 --no-cache` → `v2` (2011-03-08) remains latest (`journal_ref` empty, no erratum/comment).
- Properly URL-encoded direct `export.arxiv.org/api/query` checks (`tools/arxiv_fetch.py query` echoed `0912.2916v2` across compound queries, so direct API queries were used):
  - `all:"forcibly k-tough"` → `0`.
  - `all:"forcibly k-factor"` → `1` (`0912.2916v2` only).
  - `ti:"k-factor" AND all:toughness` → `4` (`2611.02615v1`, `2602.21577v3` — both spectral radius conditions, abstracts fetched & read via `arxiv_fetch.py abs --no-cache`; `2304.14172v3` Berge hypergraph; `2205.10874v1` tree-connected `{f,f+k}`-factors).
  - `au:Bauer AND all:"k-factor"` → `1` (`0912.2916v2` only).

## 3. Citation Graph & `#1245` Reading
- **`OpenCitations v2` (`10.1007/s00373-011-1044-z`):** `8/8` citers (exact match with Gate 1 Crossref): `10.1007/978-3-031-83864-4_7` (Bazaar–Yatauro 2025, gathering number), `10.3390/math12223518` (`arXiv:2204.07423`, DPG matching, abstract read), `10.14317/jami.2013.669` ($(a,b,k)$-critical), `10.1016/j.dam.2013.12.014` (binding number/cycle structure), `10.1016/j.disc.2011.04.034` (binding number), `10.1007/s00373-017-1854-8` (dim-6 graph), `10.1007/s00373-017-1840-1` (Hamiltonicity w/ 2-factor), `10.1007/s00373-014-1465-6` (`arXiv:1405.5760`, survey).
- **`Semantic Scholar`:**
  - `ARXIV:0912.2916`: **`HTTP 200`, `cc=11 returned=11`** — matches the 8 `OC` papers (with duplicate entries for `1854-8`, `1840-1`, `1405.5760`) **plus `CorpusId:49241497`** (*Improving Theorems in a Best Monotone Sense*, Bauer–Kahl–Schmeichel–Woodall–Yatauro, *Congr. Numer.* **216**:87–95, 2013; verified via `search_web` and `1405.5760.src` `BKSWY2` — majorization framework, no disproof reported).
  - `DOI:10.1007/s00373-011-1044-z`: `cc=1 returned=1` (`10.1016/j.disc.2011.04.034`).
  - `DOI:10.1007/s00373-014-1465-6`: **`cc=43`, all `43/43` returned** (`offset=0` + `offset=30`). Inspected recent/relevant titles and abstracts: `arXiv:2609.25196` (cliques in $K_{r+1}$-free graphs, abstract read), `arXiv:2308.00845` (component order edge connectivity, abstract read), `10.1016/j.disc.2025.114511` (bipartite binding number/$k$-factor/spectral radius), `10.3390/math11204264` (spectral conditions/vulnerability, abstract read), `10.1007/s00373-020-02239-9` (vulnerability stability), `10.1016/j.dam.2025.06.056` (multiplicative Zagreb index), `10.1016/j.dam.2024.07.016`/`2023.05.020` (Wiener-type indices).
- **`OpenCitations v2` 2nd-hop:** `10.1007/s00373-014-1465-6` (`23`), `10.1016/j.disc.2011.04.034` (`9`), `10.1016/j.dam.2013.12.014` (`2`), `10.1007/s00373-017-1840-1` (`0`), `10.14317/jami.2013.669` (`0`).
- **`OpenAlex`:** Single-work `W2050889084` (`HTTP 200`): `cited_by_count=8`, `is_retracted=False`. (`filter=cites:` `HTTP 429`.)
- **`1405.5760.src` (`#1245` direct `.src` read, 77,578 chars / 1,891 lines):** Read L610–690 (toughness `\ref{thm:331}`–`\ref{thm:333}`), L700–775 (factors `\ref{thm:342}`, `\ref{conj:343}`), L1150–1260 (relations between best monotone conditions), L1440–1545 (open comparisons), and L1555–1620 (bibitems). Cites `BBHKS12` (`0912.2916`) solely for the `2`-factor Theorem `\ref{thm:342}` and superpolynomial conjecture `conj:343`; never mentions Theorem `\ref{thm:k-factor}` or the unnumbered $k$-tough $\Rightarrow$ $k$-factor conjecture. Also lists `HNBMC1T2F` / `HNBMC2F1T` (`1`-tough $\leftrightarrow$ `2`-factor, *in preparation* in 2014). Zero synonym-shift disproofs.

## 4. `#1194` GitHub Issues / Repos & Archives
- **`api.github.com/search/issues`:**
  - Global: `"0912.2916"` (`0`), `"s00373-011-1044-z"` (`0`), `"forcibly k-tough" "k-factor"` (`0`), `"k-factor graphical" Bauer` (`0`), `"k-tough" "k-factor" "degree sequence"` (`0`), `"BBvKS" OR "kfactor-new03" OR "thm:k-factor"` (`2` unrelated: RSSHub, dojo).
  - `repo:the-omega-institute/trureturing`: `"k-tough"` (`0`), `"degree sequence" "tough"` (`0`), `"forcibly" "factor"` (`0`), `"Bauer"` (`8`, unrelated), `"k-factor"` (broadly tokenized: `616`, top 10 unrelated; HTML fallback `0912.2916` & `"k-factor" "k-tough"` → `zero=True`).
  - `repo:facebookresearch/atlas-lean`: `"k-tough"` (`1`, unrelated PR `#8006`), `"degree sequence" "tough"` (`0`), `"forcibly" "factor"` (`0`), `"Bauer"` (`44`, top 10 unrelated), `"k-factor"` (broadly tokenized: `1296`, top 10 unrelated; HTML fallback `0912.2916` & `"k-factor" "k-tough"` → `zero=True`).
- **`api.github.com/search/repositories`:** `"0912.2916"` (`0`), `"forcibly k-factor"` (`0`), `"forcibly k-tough"` (`0`).
- **Figshare (`POST`):** `0912.2916` (`5` unrelated), `forcibly k-factor graphical` (`0`), `forcibly k-tough` (`0`).
- **HexagonMath:** `0912.2916` (`0`), `k-factor graphical` (`0`), `k-tough` (`0`), `s00373-011-1044-z` (`0`).
- **Zenodo (quoted, `size=10`):** `"0912.2916"` (`0`), `"s00373-011-1044-z"` (`0`), `"forcibly k-factor"` (`0`), `"forcibly k-tough"` (`0`), `"k-factor" "k-tough" "degree sequence"` (`221` noisy telecom Rician `K`-factor hits, top 5 unrelated).
- **Web searches (`search_web`):** 8 queries covering title/DOI/erratum/disproof, `forcibly k-tough`+`forcibly k-factor`, `1405.5760`, *Congr. Numer.* 216 (`BKSWY2`), `Bauer Nevo Schmeichel` `1-tough`/`2-factor`, `10.1007/978-3-031-83864-4_7`, `10.3390/math12223518`, `1840-1`/`02239-9`/`114511`, `SJSU ScholarWorks`, and author homepages → `0` disproofs, errata, or alternative OA journal PDF copies.

## 5. Disclosed Residuals (for Gate 3)
- Paywalled journal camera-ready PDF `10.1007/s00373-011-1044-z` (*Graphs Combin.* 28(2):149–166, 2012) not directly downloaded (`v2` was posted 25 days before online-first 2011-04-02).
- `OpenAlex filter=cites:` returned `HTTP 429` (daily `$0` IP cap; single-work `W2050889084` `cited_by_count=8` matched `OC v2=8`, while `S2 ARXIV:0912.2916` gave `11/11`); `Crossref` returned `HTTP 429` on this call (`8` in Gate 1).
- `S2 CorpusId:49241497` (*Congr. Numer.* 216, 2013) detail returned `429`; full texts/abstracts of paywalled `10.1007/978-3-031-83864-4_7` (2025 gathering number), `10.1016/j.dam.2025.06.056`, and `10.1016/j.disc.2025.114511` were unavailable via S2.
- `trureturing`/`atlas-lean` tokenized `"k-factor"` tail (`616`/`1296`), `S2 1405.5760` 4 undated repository stubs (`CorpusId` `278282921`, `277511057`, `294979668`, `295101402`), and `HNBMC1T2F`/`HNBMC2F1T` (*in preparation* in 2014).
