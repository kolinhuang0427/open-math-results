# Gate 3 Final Novelty Check — `bourhis-1406.7801-linmq-containment`

- **Checker:** `watch-1` (strict role separation: author = `scout-3`, math check = `check-2`, Gate 2 = `watch-4`, blind Pro audit = `audit-2`)
- **Timestamp:** `2026-12-21T10:20Z–10:24Z`
- **Verdict:** **`PASS` (no pre-emption found; `CV94` paywall & API residuals disclosed below)**
- **Target Scope:** `arXiv:1406.7801v1` (`conc.tex` L27–39, `resume.tex` L5–7) / *IJCAI 2015* pp. 2826–2832 (`https://www.ijcai.org/Proceedings/15/Papers/400.pdf`, Table 1 row 1 col. 1): `linMDatalog(const) ⊆ UCQ` and zero-const Boolean `linMQ ⊆ UCQ` are **`coNEXPTIME`-complete** (collapsing to `PSPACE` when $\mathrm{const}(P_1) = \emptyset$; explicit non-claim for recursive $L \neq \mathrm{UCQ}$ upper bounds and $k \ge 1$).

## 1. Independent Citation Graph Expansion (Beyond Gate 2)

Gate 2 (`watch-4`) pulled `S2 ARXIV:1406.7801` (`6/6`). At Gate 3 we additionally pulled the **separate conference record *IJCAI 2015* (*Reasonable Highly Expressive Query Languages*)** and **Chaudhuri–Vardi (1994, *PODS '94*)** with citation contexts:

- **Semantic Scholar `CorpusId:13927730` (`conf/ijcai/BourhisKR15`, `HTTP 200`, `17/17`, `next=None`):** ALL 17 citers checked:
  - `Carral–Lukasiewicz–Thomsen` (*KR 2024*, `10.24963/kr.2024/22`, open PDF `/tmp/clt24.pdf` **PDFKit-scanned**): cites BKR15 only once as background on query-language expressivity.
  - `Bednarczyk–Rudolph` (*IJCAI 2019*, `10.24963/ijcai.2019/212`, open PDF `/tmp/br19.pdf` **PDFKit-scanned**): cites BKR15 only as background (`qfhcp` / expressive query languages).
  - `Feier–Kuusisto–Lutz` (`arXiv:1701.02231`, *LMCS 2019*): `.src` scanned — `lmcssubmission.tex` only cites BKR15 at L3278; covers MDDLog/MMSNP/`ALC` rewritability (`2NExpTime`).
  - `Bodirsky–Knäuer–Rudolph` (`arXiv:2010.05677`, *TOCL 2026*): `.src` scanned — GSO/Datalog expressibility & flag-and-check definition only.
  - `Amarilli–Bourhis–Mengel–Schleich` (`arXiv:1811.02944`), `Amarilli–Bourhis–Monet–Senellart` (`arXiv:1808.04663`): `.src` scanned — `0` hits on `linMQ`/`linMDatalog`/`coNExpTime`.
  - `Ferrarotti–Baaz–Voronkov` (`arXiv:1804.05926`), `Zhang–Zhou–You` (`arXiv:1604.05006`): `.src` scanned — background citations only.
  - `Benedikt–Bourhis–Gottlob–Senellart` (*TOCL 2020*, `10.1145/3344514`): paywalled VoR unread; S2 context checked (below) + `search_web` — studies (non-linear) monadic Datalog, tree validity, and limited-access containment (`2EXPTIME`), citing CV94 only for non-linear unary MDL ⊆ rooted UCQ `coNEXPTIME`.
  - `Benedikt–Bourhis–Vanden Boom` (*LICS 2016*, `10.1145/2933575.2933592`): checked via `search_web` — decidable fixpoint logics w/ unguarded parameters (`GFP-UP`/`UNFP-UP`/`GNFP-UP`), disjoint.
  - `Bourhis–Lutz` (*KR 2016*, `arXiv:2010.11842`), `Reutter–Romero–Vardi` (*ICDT 2015 / TOCS 2017*), `Leinberger–Lämmel–Staab` (`1610.07033`), `Carral–Krötzsch–Marx–Ozaki–Rudolph` (*ICDT 2018*), `Augé–Bidoit` (*ADBIS 2019*), `Krötzsch–Rudolph` (*KI 2016*), `Explorer TriAL` (2017): all disjoint.
- **Semantic Scholar `DOI:10.1145/182591.182604` (`CV94`, *PODS '94*, `HTTP 200`, `32/32`, `next=None`) + citation contexts:**
  - `.src` scanned `2008.10986` (`DatalogCQAC.tex` L241–243: only notes CQ ⊆ linear monadic Datalog is `NP`-complete), `2003.05898` (monotonic determinacy), `2610.22442` (SQL equivalence refutation, `0` hits).
  - Citation contexts of `BBGS19` (`TOCL 2020`), `BBS12` (`ICALP 2012`), `BHLW16` (`2011.09836`), `Barceló–Romero–Vardi` (*PODS 2014*), `Benedikt` (*PODS 2018*), `Benedikt–Gottlob` (*PVLDB 2010*): none mention a `coNEXPTIME` bound for **linear** monadic Datalog (with or without constants) in UCQ! All `coNEXPTIME` references to CV94 concern **non-linear** unary MDL in rooted UCQ.
- **OpenCitations v2 (`HTTP 200`):** `10.48550/arxiv.1406.7801`: `0`; `10.1145/182591.182604` (`CV94`): `14`; `10.1006/jcss.1997.1452` (`CV97`): `28`.
- **OpenAlex single-work `W1577842155` (`HTTP 200`):** `cited_by_count=7` (note `S2 ARXIV:1406.7801` `6/6` at Gate 2 + `S2 IJCAI15` `17/17` here).

## 2. Local, arXiv, Repository, & Web Verification

- **`tools/arxiv_fetch.py abs 1406.7801`:** single version `v1` (`2014-06-30`), `Comments: 20 pages`, no journal-ref/erratum.
- **`tools/arxiv_fetch.py query`:**
  - `au:Bourhis AND (all:"containment" OR all:"Datalog")` (`8` hits — none resolving `linMQ`/`linMDatalog(const) ⊆ UCQ`).
  - `au:Rudolph AND all:"flag"` (`0` relevant hits).
  - `all:"monadic linear Datalog" OR all:"linear monadic Datalog"` (`2` hits: `1203.1347v1` caterpillar dualities; **`2501.13762v1`** Artale–Gnatenko–Ryzhikov–Zakharyaschev *ICDT 2025* linear monadic Datalog w/ LTL operators — `.src` scanned directly, `0` hits on `1406.7801`/`conexp`/`nexptime`/`contain` of `linMDatalog(const) ⊆ UCQ`).
- **`tools/novelty_grep.py`:** `1` unrelated hit (`watch/snapshots/watch-3/oa-recheck-batchA-2026-12-21.md:1603`, `CV97` citation).
- **`tools/isitsolved_watch.py query`:** `{}` for `1406.7801`, `linMQ`, `monadic Datalog`, `Bourhis`.
- **HexagonMath (`?q=...`, `HTTP 200`):** `0` hits for `1406.7801`, `linMQ`, `linMDatalog`, `monadic Datalog`, `Chaudhuri Vardi`.
- **HAL API (`HTTP 200`):** `1406.7801`: `0`; `Reasonable Highly Expressive Query Languages`: `1` (`hal-01211282v1`, self); `linear monadic Datalog`: `4` (`hal-00021966v1` 2003, `hal-00809297v1` 2013 thesis, `hal-01098974v1` = `1406.7801` self, `hal-02492780v6` 2022 jumping evaluation of nested RPQs — abstract checked, disjoint).
- **Zenodo API (`HTTP 200`):** `0` relevant hits across `1406.7801`, `Reasonable Highly Expressive Query Languages`, `linear monadic Datalog`.
- **GitHub REST `search/issues` (`HTTP 200`):** `0` hits for `"1406.7801"`, `"Reasonable Highly Expressive Query Languages"`, `"linMDatalog"`.
- **`search_web` (`7` queries):** CV94 *PODS '94*, linear monadic Datalog containment (`PSPACE`/`coNEXPTIME`/`NEXPTIME`), BKR *IJCAI 2015* (`2016..2026`), BBS 2012, BBGS 2019, Benedikt–Bourhis–Vanden Boom *LICS 2016*, monadic Datalog constants `coNEXPTIME` — no prior resolution or erratum found.

## 3. Disclosed Gaps & Residuals (Must Be Carried Into `RESULTS.md` Entry)

1. **`CV94` full text paywalled / unread (`10.1145/182591.182604`, *PODS '94*, pp. 107–116):** `S2 openAccessPdf` is empty and ACM DL is paywalled. Because `CV97` (*JCSS* **54(1):61–78**) defers monadic linear programs to `CV94` (p. 32), **a human check of `CV94` is still needed** to confirm whether `CV94`'s `PSPACE` upper bound for `LinMDlog ⊆ UCQ` excluded constants (consistent with `PROOF.md`'s `coNEXPTIME`-completeness with 2 constants and `PSPACE` collapse without constants) or directly conflicts with it.
2. **OpenAlex `filter=cites:W1577842155` & `search=`:** `HTTP 429` (shared IP daily budget exhausted; resets `~2026-12-22T04:40Z`; single-work `W1577842155` returned `200`, `cited_by_count=7`).
3. **Semantic Scholar `ARXIV:1406.7801` & `search?query=RHEQL`:** `HTTP 429` at Gate 3 (`ARXIV:1406.7801` `6/6` already closed at Gate 2; `IJCAI15` `17/17` + `CV94` `32/32` closed here at Gate 3).
4. **Paywalled / unread full texts:** `BBGS` (*TOCL 2020*, `10.1145/3344514`), `BBS12` (*ICALP 2012*), `Benedikt–Bourhis–Vanden Boom` (*LICS 2016*), `RRV17` (*TOCS*), `Augé–Bidoit` (*ADBIS 2019*), `Krötzsch–Rudolph` (*KI 2016*), `Explorer TriAL` (2017), `Benedikt–Barceló–Romero–Vardi` (*PODS 2014*), `hal-00809297v1` (2013 thesis body), `hal-02492780v6` (2022 body).
5. **Not directly accessible:** Google Scholar, DBLP (empty/Anubis).
