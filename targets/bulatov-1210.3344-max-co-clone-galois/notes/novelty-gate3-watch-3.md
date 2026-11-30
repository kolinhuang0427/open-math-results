# Gate 3 Novelty & Literature Verification Receipt — `bulatov-1210.3344-max-co-clone-galois`

- **Verifier:** `watch-3`
- **Timestamp (UTC):** `2026-11-30T08:06:05Z`
- **Verdict:** **PASS** (no prior publication, preprint, erratum/corrigendum, competing AI repository, or forum post found settling Problem 2 `pro:max-quantification` on $|D| \ge 3$, Problem 1 `pro:max-implementation` on $D = \{0, 1\}$, or refuting `lem:max-clones-implementations`).
- **Target candidate files checked:**
  - `targets/bulatov-1210.3344-max-co-clone-galois/TARGET.md` (`owner: attack-6`, `status: candidate`)
  - `targets/bulatov-1210.3344-max-co-clone-galois/PROOF.md` (`L1–301`: Theorem 1 negative settlement of Problem 2 for $|D| \ge 3$; Theorem 2 positive settlement of Problem 1 for $|D| = 2$ with $|D| \ge 3$ noted open; Proposition 3(a) refutation of `lem:max-clones-implementations` + 3(b) non-regular 6-element max-co-clone)
  - `targets/bulatov-1210.3344-max-co-clone-galois/verify.py` (executed directly: `PASS`, exit `0`)
  - `targets/bulatov-1210.3344-max-co-clone-galois/notes/lit-check.md`

## 1. Primary Source & Statement Verification
- Inspected `tools/.arxiv_cache/eprint/1210.3344/size-mon-journ.tex` (`L540–665`) and `tools/.arxiv_cache/abs/1210.3344.html`:
  - `arXiv:1210.3344v1` (2012-10-11, 28 pages, sole arXiv version; Andrei A. Bulatov & Amir Hedayaty, *"Galois correspondence for counting quantifiers"*).
  - Verified verbatim Lemma `lem:max-clones-implementations` (`L540–610`), Problem 1 `pro:max-implementation` (`L616–621`), and Problem 2 `pro:max-quantification` (`L653–658`).
  - Also verified `1210.3344` §2 `L629–634` (author remark on Boolean max-quantification vs total surjective functions) and abstract explicitly stating: *"While we were unable to identify a Galois correspondence for partial clones closed under max-implementation and max-quantification, we obtain such results for slightly different type of closure operators, k-existential quantification."*

## 2. Exact Searches Run & Observed Results

| Source | Exact Query / Endpoint | Result |
|---|---|---|
| Local novelty grep | `.venv/bin/python tools/novelty_grep.py targets/bulatov-1210.3344-max-co-clone-galois/TARGET.md` | `0 lines across 0/2053 files in 0.73s` |
| `watch/snapshots/discovered/` | `grep -rniE '1210\.3344\|Hedayaty\|max-co-clone\|max-implementation\|max-quantification\|ismvl\.2012\.46\|s00012-015-0336-1' watch/snapshots/discovered/` | `0` matches |
| `isitsolved.com` cache/watch | `.venv/bin/python tools/isitsolved_watch.py query "1210.3344" "Bulatov" "Hedayaty" "max-co-clone" "max-implementation" "max-quantification" "10.1109/ismvl.2012.46" "s00012-015-0336-1"` | `0` hits for `1210.3344`/`Bulatov`/`Hedayaty`/`10.1109/ismvl.2012.46`/`s00012-015-0336-1`; unrelated hits only on generic substring matching (`max-co-clone`: `2`, `max-implementation`: `20`, `max-quantification`: `19`) |
| `lefttosolve.com` | `https://lefttosolve.com/api/problems?search=Bulatov` | Top-30 feed unaffected; `0` matching items |
| Zenodo API | `https://zenodo.org/api/records?q="max-co-clone"+OR+"Bulatov Hedayaty"+"counting quantifiers"` | `total: 0` |
| GitHub repos & code | `gh search repos "1210.3344" OR "max-co-clone" OR "max-implementation" OR "max-quantification"`; `gh search code "1210.3344" OR "max-co-clone" OR "max-quantification"` | `gh search repos` returned `2,825` generic `"max-implementation"` software repos (top `30` checked, `0` math/CSP); `gh search code` returned `0` results |
| Crossref (*ISMVL 2012*, *AU 2015*, *ISMVL 2013*, *JMVLSC 2015*) | `works/10.1109/ismvl.2012.46`, `works/10.1007/s00012-015-0336-1`, `works/10.1109/ismvl.2013.16`, `works?query.title=Galois+Correspondence+for+Counting+Quantifiers&query.author=Bulatov` | *ISMVL 2012* `is-referenced-by-count: 3`; *AU 2015* `is-referenced-by-count: 0`; *ISMVL 2013* `is-referenced-by-count: 0`; *JMVLSC* 2015 (`24(5–6):405–424`) has no Crossref DOI entry |
| OpenCitations | `citations/doi:10.1109/ismvl.2012.46`, `10.1007/s00012-015-0336-1`, `10.1109/ismvl.2013.16`, `10.4230/LIPIcs.MFCS.2018.11` | `ismvl.2012.46`: `3` citers (`10.1109/ismvl.2013.16`, `10.1007/978-3-319-06686-8_20` / `arXiv:1312.7605v1`, `arXiv:1210.3344v1`); `0` citers for `s00012-015-0336-1`, `ismvl.2013.16`, and `LIPIcs.MFCS.2018.11` |
| Semantic Scholar | `DOI:10.1109/ismvl.2012.46`, `DOI:10.1007/s00012-015-0336-1`, `DOI:10.4230/LIPIcs.MFCS.2018.11`, `DOI:10.4230/DFU.Vol7.15301.8`, `DOI:10.1137/140981332` | *ISMVL 2012* (`citationCount: 4`: Madelaine–Martin MFCS 2018, Martin–Stacho CSR 2014 `1312.7605`, Bulatov ISMVL 2013 / AU 2015, Madelaine–Martin–Stacho CSR 2012 / SICOMP `1112.2974`); *AU 2015* (`citationCount: 2`: Jerrum Dagstuhl 2017 `DFU.Vol7.15301.8` + volume entry); MFCS 2018 (`0` citations); Jerrum 2017 (`3` citations); CSR 2012 (`10` citations) |
| arXiv API | `.venv/bin/python tools/arxiv_fetch.py query "max-co-clone OR max-implementation OR max-quantification OR Bulatov Hedayaty" --max-results 10` | `1,224` total broad matches; top results unrelated; `1210.3344v1` remains sole pre-print on max-co-clones |
| Cached arXiv eprints | `grep -rniE 'max-implementation\|max-quantification\|max-co-clone\|1210\.3344\|Hedayaty' tools/.arxiv_cache/eprint/` (3,759 dirs) | Only `1210.3344/size-mon-journ.tex` and `1312.7605/cq-2-arxiv-1.tex` (`L2887–2897` read directly: Martin–Stacho 2014 explicitly notes no simple algebraic method is known for counting quantifiers) |
| Web search (`search_web`) | 6 targeted queries (`1210.3344` / *JMVLSC* 24(5–6):405–424, `10.1109/ismvl.2012.46`, `10.1007/s00012-015-0336-1`, erratum/corrigendum check, Madelaine–Martin MFCS 2018, Jerrum 2017, Hedayaty 2015–2026) | Confirmed *JMVLSC* 2015 is the journal publication of `1210.3344`; `0` errata/corrigenda to `lem:max-clones-implementations` and `0` resolutions of Problem 1 or Problem 2 found |

## 3. Near-Misses & Why They Do Not Settle the Exact Statements
- **Bulatov & Hedayaty (`arXiv:1210.3344v1` / *ISMVL 2012* / *JMVLSC* 2015):** Establishes the Galois correspondence only for $k$-existential quantification (`k`-subset-surjective partial functions) and leaves both `pro:max-implementation` (Problem 1) and `pro:max-quantification` (Problem 2) open; `lem:max-clones-implementations` (`L540–610`) was published with the suboptimal-extension tie-breaking flaw refuted in Proposition 3(a).
- **Bulatov (*ISMVL 2013* `10.1109/ismvl.2013.16` / *Algebra Universalis* 2015 `10.1007/s00012-015-0336-1`):** Classifies the lattice of Boolean max-co-clones on $\{0, 1\}$ (also included in `1210.3344v1` §4 `tab:max-post`) and shows all Boolean max-co-clones coincide with regular co-clones, without giving a functional class $\mathcal{F}_2 \subseteq \mathrm{pOp}(\{0,1\})$ and closure operator $[\cdot]$ solving Problem 1, and without settling Problem 2 or finite $|D| \ge 3$ obstructions.
- **Martin & Stacho (`arXiv:1312.7605v1` / *CSR 2014*), Madelaine & Martin (`LIPIcs.MFCS.2018.11`), and Jerrum (`DFU.Vol7.15301.8`, 2017):** Study CSPs with counting quantifiers ($\exists^{\ge j}$) or survey `#CSP` dichotomies/FPRAS; none construct or refute a Galois correspondence for $\langle \Gamma \rangle_{\max}$ or $\langle \Gamma \rangle_{\max\text{-}\exists}$, nor fix `lem:max-clones-implementations`.
- **Chen–Dyer–Goldberg–Jerrum–Lu–McQuillan–Richerby (*JCSS* 2015, `10.1016/j.jcss.2014.06.006`):** Establishes approximation complexity trichotomies for conservative weighted `#CSP`, not Galois dualities for max-co-clones.

## 4. Explicit Coverage Limits / Gaps
- **Rate limits (`429`):** OpenAlex API (`works?search=...`, `filter=doi:...`) and Semantic Scholar `ARXIV:1210.3344` / `ARXIV:1312.7605` returned HTTP `429: Too Many Requests` (`S2` queries for `10.1109/ismvl.2012.46`, `10.1007/s00012-015-0336-1`, `10.1137/140981332`, `10.4230/LIPIcs.MFCS.2018.11`, and `10.4230/DFU.Vol7.15301.8` succeeded).
- **Paywalled / unretrieved full PDFs:** *JMVLSC* 24(5–6):405–424 (2015, Old City Publishing), *ISMVL 2012*, *ISMVL 2013*, *Algebra Universalis* 2015, and Dagstuhl PDFs (`MFCS 2018.11`, `DFU.Vol7.15301.8`) were not opened beyond `arXiv:1210.3344v1` (`size-mon-journ.tex`), `1312.7605` (`cq-2-arxiv-1.tex`), Crossref/OpenCitations/S2 metadata, and `search_web` summaries.
- **Offline / unindexed repos:** Private or unindexed repositories outside GitHub public code search and `watch/snapshots/discovered/` (`0` hits) are uncovered.
