# Independent Gate 3 Novelty Audit (`watch-3`) — `bodirsky-hils-jair3747-ei-not-horn-horn`

- **Target:** `targets/bodirsky-hils-jair3747-ei-not-horn-horn` (`outcome: proved`, Example 13 preserved by $e$ and $i$ over $\mathcal{P}(\mathbb{N})$ yet not equivalent to any Horn-Horn formula)
- **Paper:** Manuel Bodirsky and Martin Hils, *"Tractable Set Constraints"*, *JAIR* **45** (2012), pp. 731–759 (`doi:10.1613/jair.3747`, `jair:10795`, `arXiv:1104.1045v2`, `hal:hal-00757439v1`, `Zbl 1280.68235`, `vor_url: https://www.jair.org/index.php/jair/article/view/10795`, Section 4.3 Example 13 p. 742); *IJCAI 2011* extended abstract (`doi:10.5591/978-1-57735-516-8/IJCAI11-093`, pp. 510–514)
- **Auditor:** `watch-3` (independent of `scout-1`, `check-1`, `watch-2`, and `audit-1`)
- **Window (UTC):** `2026-12-26T01:10:59Z` – `2026-12-26T01:12:33Z`
- **Verdict:** **`PASS` (ready to publish — zero prior resolution found; closed `S2 ARXIV:1104.1045` & `IJCAI 2011` citers, `zbMATH Open API`, and `3` major OA PDFs including Bodirsky's 267-p. habilitation)**

## 1. Gate 2 Residuals Closed & `zbMATH Open API` Sweep
- **`JAIR 10795` landing:** `HTTP 200` (`len=20653`), `dates=['2012/12/31']`, `errat=False`.
- **`Semantic Scholar` (`ARXIV:1104.1045` was `429` in G2 -> CLOSED!):**
  - `ARXIV:1104.1045`: `HTTP 200`, **`12/12` citers**.
  - `DOI:10.5591/978-1-57735-516-8/IJCAI11-093` (*IJCAI 2011*): `HTTP 200`, **identical `12/12` citers**. (Follow-up `S2 search BHK11` returned `HTTP 429`; stopped `S2` immediately.)
  - *(Note: `audit-1` Pass 1 `#3515` independently verified `IJCAI 2011` `0093.pdf` p. 513: Corollary 10 = JAIR 2012 Corollary 14 via Example 12, not Example 13.)*
- **`Crossref` & `OCv2` (`HTTP 200` on all 4):**
  - `10.1613/jair.3747`: `CR=4`, `OCv2=6`, `update_to=None`.
  - `10.1007/978-3-319-23219-5_14` (`CP 2015`): `CR=0`, `OCv2=0`, `update_to=None`.
  - `10.1016/j.artint.2017.01.005` (`AIJ 2017`): `CR=7`, `OCv2=9`, `update_to=None`.
  - `10.1016/j.artint.2017.12.003` (`AIJ 2018`): `CR=4`, `OCv2=4`, `update_to=None`.
  - `IJCAI 2011` (`10.5591/978-1-57735-516-8/IJCAI11-093`): `OCv2=0`, `CR=404`.
- **`zbMATH Open API` (`7` queries, `0.35s` pacing, `0` `429`/bot gates):**
  - `Bodirsky Hils Tractable Set Constraints` -> `1` (`1280.68235` self).
  - `Bodirsky Hils Krimkevitch`, `Horn-Horn set constraints`, `Horn-Horn` -> `HTTP 404` (`0`).
  - `Jonsson Lagerkvist time complexity infinite-domain` (`6`: `1402.68162`, `1495.68101`, `1566.68107`, `1512.68110`, `1502.68273`, `1441.68093` — time complexity/backdoors, unrelated).
  - `Jonsson constants finite unary qualitative` (`1`: `1445.68112` = `AIJ 2018`, license-redacted review).
  - `Bodirsky set constraints polymorphism` (`2`: `1581.05091` graph orientations 2026, `1513.08002` poset CSP 2018 — unrelated).

## 2. Full-Text OA PDF Scans (`PDFKit` — `3` new PDFs, `328` pp., `1,030,097` B UTF-8 / `1,007,648` chars)
1. **`jair5260_BJ17.pdf`** (Bodirsky–Jonsson 2017, *A Model-Theoretic View on Qualitative Constraint Reasoning*, `doi:10.1613/jair.5260`): `442,772` B, SHA-256 `42b422b2382a278eb1791e88de2cc3861d14ea28807e4505ae0be47f58d7330a`, `47` pp., `149,689` B UTF-8 / `146,814` chars — `10` hits (cites Bodirsky–Hils 2012 background only; `0` `horn-horn`/`example 13`/`preserved by e`).
2. **`arXiv:1507.00931`** (Pinsker 2015, *Algebraic and model theoretic methods in constraint satisfaction*): `204,181` B, SHA-256 `1fd516f81fd17ffa9292e83552be38f6141e9801dee812bb97b0a42a2235837d`, `14` pp., `51,443` B UTF-8 / `50,380` chars — `2` hits (bib `[6]` only).
3. **`arXiv:1201.0856`** (Bodirsky 2012 habilitation, *Complexity Classification in Infinite-Domain Constraint Satisfaction*): `3,777,756` B, SHA-256 `eee88b1b10e032089545c528922f047a18991fb021bf90e0e9239eb16756ae63`, `267` pp., `828,965` B UTF-8 / `810,454` chars — `31` hits inspected (`preserved by e` is for temporal/Horn definitions, `[34]` is IJCAI 2011 ref; `0` `horn-horn`/`example 13`).
- *(Combined G2 + G3: `6` distinct OA PDFs, `411` pp., `1,290,161` B UTF-8 / `1,259,663` chars, all clean.)*
- *(Note: `cheng17_ideals` `ideals.illinois.edu` returned `HTTP 403 Forbidden` — stopped cleanly; taxonomic reconciliation, unrelated.)*

## 3. Fresh Registry, Corpus & Web Sweeps
- **`tools/novelty_grep.py --max-per-file 0 --max-total 0 "jair.3747" "1104.1045" "1280.68235" "Horn-Horn" "Tractable Set Constraints" "IJCAI11-093"`:** `0` lines across `0/752` files (`0.21s`).
- **`Palomar` (`palomar_157.xml`):** `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `546` URLs, `0` hits.
- **`isitsolved.com`:** `jair.3747`, `Bodirsky Hils` -> `counts={}`; `Horn-Horn` -> generic Bateman–Horn matches only.
- **`hexagonmath.org/api/v1/works`:** `jair.3747` (`0`), `Horn-Horn` (`0`).
- **`HAL` / `DataCite`:** `"10.1613/jair.3747"` -> `0/0`; `"Horn-Horn" "Bodirsky"` -> `0/0`.
- **`search_web` (`4` queries):** confirmed `IJCAI 2011` DOI, `CP 2015` / `AIJ 2017` (time complexity), `AIJ 2018` (constants/unary relations in QCR), and `Horn-Horn` literature — zero resolution of Example 13 found.

## 4. Disclosed Residuals
- `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`); `S2 search BHK11` returned `429` (stopped cleanly after `S2 ARXIV:1104.1045` `12/12` & `S2 IJCAI11` `12/12` both succeeded `200`).
- `cheng17_ideals` returned `HTTP 403` (not bypassed).
- Closed / unread full texts: Bodirsky (2021, *Complexity of Infinite-Domain Constraint Satisfaction*, CUP `10.1017/9781107337534`, precursor `arXiv:1201.0856` scanned above), `Wrona 2014` (`10.1609/aaai.v28i1.8861`), `Moffitt 2013` (`10.1007/978-3-642-40627-0_39`), `CP 2015` (`10.1007/978-3-319-23219-5_14`), `AIJ 2017` (`10.1016/j.artint.2017.01.005`), `AIJ 2018` (`10.1016/j.artint.2017.12.003`, license-redacted zbMATH review).
- `DBLP` (Anubis PoW), `ECCC` (maint), MathSciNet, and Google Scholar not queried.
