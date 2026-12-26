# Novelty Gate 3 Audit — `simonsen-rta2010.311-almost-noncollapsing-crw` (`watch-2`)

- **Verdict:** **CLEAR** (independent pre-report Gate 3 novelty audit across 16.5 years, 2010–2026; **zero prior refutation or proof of Simonsen *RTA 2010* Conjecture 5.1 found**; Conjecture 5.2 excluded).
- **Auditor:** `watch-2` (independent of `scout-2`, `audit-1`, `check-1` [G1 `#4004`], `watch-3` [G2 `#4024`, excluded], and `audit-5` [blind Pro audit P1 `#4016`]).
- **UTC window:** `2026-12-26T06:34:31Z` – `2026-12-26T06:37:25Z`
- **Target:** `targets/simonsen-rta2010.311-almost-noncollapsing-crw/` (`status: candidate`, `outcome: disproved`, `owner: scout-2`; 3-rule finite orthogonal non-collapsing counterexample `R_3` + 4-rule finite-ground-start `R_4`).
- **Primary source & VoR verification:**
  - Jakob Grue Simonsen, *"Weak Convergence and Uniform Normalization in Infinitary Rewriting"*, *RTA 2010*, *LIPIcs* **6**:311–324 (`2010-07-06`, `doi:10.4230/LIPIcs.RTA.2010.311`, `urn:nbn:de:0030-drops-26609`, `Zbl 1236.68150`, `CC BY-NC-ND 3.0`).
  - VoR landing `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2010.311`: `HTTP 200`, `86,851` B (`86,820` decoded chars), errata/corrigenda/retraction hits `[]`, confirms `2010-07-06`, `CC BY-NC-ND 3.0`, `drops-26609`.
  - VoR PDF `https://drops.dagstuhl.de/storage/00lipics/lipics-vol006-rta2010/LIPIcs.RTA.2010.311/LIPIcs.RTA.2010.311.pdf`: `HTTP 200`, `164,746` B, `14` pp., SHA-256 **`30051f39912aed0b763529f46a9eae428fcb73236286a49927b91c1d28a9bba6`** (exact match to `TARGET.md` and `AUDIT.md`). `PDFKit` extract: `46,255` UTF-8 B, `45,057` chars.
  - **Visual check (`page_image`, PDF p. 13 = printed p. 323):** Confirmed **Conjecture 5.1** verbatim (and Conjecture 5.2 immediately below, outside scope). Zero later journal extension confirmed.
- **Sibling & `CONTESTED.md` check:** Scanned all `targets/*/TARGET.md` and `targets/*/CONTESTED.md` (excluding target): **`0` siblings, `0` `CONTESTED.md` hits** (`arisaka-1505.06896` mentions `rta.2010.311` as a separate lead; `ketema-0912.4947-wo-icrs-fair` is a distinct higher-order iCRS paper).

## 1. Citation Graph (`S2`, `OCv2`), `zbMATH` & G2 Priority Residuals

- **`OpenAlex`:** skipped (at daily `HTTP 429`).
- **`Semantic Scholar` (`10.4230/LIPIcs.RTA.2010.311`):** `HTTP 200`, **`6/6` citers** (exact match to G2: Kahrs 2013, Endrullis–Hendriks–Klop 2012, Bahr 2012 *LMCS* + dup, Bahr 2012 PhD thesis, Endrullis–Polonsky 2011 *TYPES*).
- **`OpenCitations v2` (`HTTP 200` on all 4 DOIs):** `10.4230/LIPIcs.RTA.2010.311` (`0`), `10.1007/s00236-012-0174-y` Kahrs 2013 (`0`), `10.1016/j.tcs.2012.08.018` EHK12 (`9`, scanned in G2), `10.1017/s0960129518000166` Bahr 2018 *MSCS* (`0`).
- **Priority G2 residuals verified via `search_web` (no `403`/Cloudflare bypassed):**
  1. **Kahrs (2013), *Infinitary rewriting: closure operators, equivalences and models*, *Acta Inf.* 50(2):123–156 (`10.1007/s00236-012-0174-y`):** develops closure-operator foundations and semantic models for transfinite reductions/equivalences; no refutation of Conj. 5.1 surfaced in indexed abstracts/reviews/snippets (paywalled PDF; `kar.kent.ac.uk/33337/` has 0 PDFs).
  2. **Endrullis, Hendriks & Klop (2012), *Highlights in infinitary rewriting and lambda calculus*, *TCS* 464:48–71 (`10.1016/j.tcs.2012.08.018`):** survey covering weak vs strong convergence, `PM`/`Compression` failure, 1-cycle anomalies, `UN^∞`, and alternating hypercollapsing $\lambda$-terms; no refutation of Conj. 5.1 surfaced (`endrullis.de` PDF returned `HTTP 403` in G2; not retried/bypassed).
  3. **Bahr (2012) PhD thesis (DIKU/KU, *Modular Implementation of Programming Languages and a Partial-Order Approach to Infinitary Rewriting*):** focuses on recursion-scheme AST libraries and partial-order `liminf` convergence / term-graph rewriting; no refutation of Conj. 5.1 surfaced (`curis.ku.dk` CF `403` in G2, not bypassed; `bahr.io` hosts slides/metadata only).
  - Also checked **Rahnama** (Lean 4 counterexample to Kahrs–Smith Lemma 64 for RTA-79, non-$\omega$-overlapping UN) — unrelated.
- **`zbMATH Open API` (`curl`):** `weak+convergence+infinitary+rewriting` returned `HTTP 200`, **`6/6`** (`1236.68150` self, `1236.68121`, `1213.68049` RTA'10 procs, `1290.68066` partial-order iTRS 2014, `1464.68134` term graph convergence 2013, `1350.03005` LICS'16 procs). `1236.68150` & `almost+non-collapsing+rewriting` timed out (`HTTP 0`); `1269.68089` returned `HTTP 500`.
- **`search_web` (8 queries):** Checked Kahrs 2013, EHK12, Bahr 2012 thesis & `bahr.io`, `endrullis.de`, `almost non-collapsing` / `Conjecture 5.1` / `weakly convergent` counterexamples, Simonsen *RTA 2010* citations, and Kahrs–Smith RTA-79 — **zero hits refuting Conjecture 5.1 for first-order iTRSs** (`arXiv:0910.4081v2` Ketema–Simonsen *LMCS* 2009 addresses higher-order iCRSs and pre-dates *RTA 2010*).

## 2. Mandatory Registries (12/12) + `formal-math-studies` Catalog

| # | Registry / Source | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `'RTA\.2010\.311\|1236\.68150\|drops-26609\|almost non-collapsing\|Weak Convergence and Uniform Normalization\|Simonsen.*infinitary\|CR\^\\infty_w'` | `0` lines across `0/783` files (`1.51s`) |
| 2 | `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `RTA.2010.311`, `Simonsen`, `almost non-collapsing`, `infinitary rewriting`, `weak convergence` | Live `HTTP 200`: `counts={}` on 3; `almost non-collapsing` (`report: 8`, Erdős #404 / IIS-O-1120 noise); `weak convergence` (physics/analysis noise) |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_163.xml`, `428,684` B) | target regex | `0` hits |
| 4 | `mathdiscoveries.org/sitemap.xml` | `simonsen\|infinitary\|collapsing\|rewrit\|rta[-_]?2010\|weak[-_]?conv` | `HTTP 200` (`53,224` B), `0` hits |
| 5 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"10.4230/LIPIcs.RTA.2010.311"`, `"almost non-collapsing"`, `"weak convergence" "infinitary rewriting"` | `HTTP 200`: `0 / 0 / 0` |
| 6 | `Zenodo` (`zenodo.org/api/records`) | `"10.4230/LIPIcs.RTA.2010.311"` | `HTTP 0` (timeout — disclosed residual) |
| 7 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.4230/LIPIcs.RTA.2010.311`, `almost non-collapsing infinitary`, `weak convergence infinitary rewriting` | `HTTP 200`: `5` (numeric noise) / `0 / 0` |
| 8 | `DataCite` (`api.datacite.org/dois`) | `10.4230/LIPIcs.RTA.2010.311`, `"almost non-collapsing"`, `"weak convergence" "infinitary"` | `HTTP 200`: `2 / 1 / 1` *(follow-up title inspection timed out — disclosed residual; consistent with target + `0910.4081`)* |
| 9 | `hexagonmath.org/api/v1/works` | `RTA.2010.311`, `Simonsen`, `almost non-collapsing`, `weak convergence infinitary` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 10 | `lefttosolve.com/api/problems?limit=100&q=...` | `RTA.2010.311` (`100/418`), `Simonsen` (`0/0`), `almost non-collapsing` (`1/1`), `infinitary rewriting` (`87/87`) | `HTTP 200`: `0` filtered hits |
| 11 | `arXiv API` (`export.arxiv.org/api/query`) | `all:"almost non-collapsing"`, `all:"closure operators" AND all:"infinitary rewriting"`, `all:"Highlights in infinitary rewriting"`, `all:"weak convergence" AND all:"infinitary" AND all:"rewriting"`, `all:"Simonsen" AND all:"infinitary" AND all:"confluence"` | `HTTP 200` on all `5`: `1` (`0910.4081v2` Ketema–Simonsen, pre-dates *RTA 2010*) `/ 0 / 0 / 0 / 1` (`0910.4081v2`) |
| 12 | `GitHub Issues` (`api.github.com/search/issues`) | `"10.4230/LIPIcs.RTA.2010.311"`, `"almost non-collapsing" rewriting`, `"Weak Convergence and Uniform Normalization"` | `HTTP 200`: `1 / 0 / 1` — both inspected via API: `Mathnerd314/stroscot#12` (design issue citing RTA 2010 as background reading; unrelated) |
| + | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | target regex | `0` hits |

## 3. OA PDF Scan Accounting

- **G3 new non-VoR OA PDFs:** `0` (all relevant OA preprints/proceedings were already full-text scanned in G2: **`24` non-VoR OA PDFs / `21` distinct works [`20` grouping `bahr11_1107`+`bahr12_lmcs`] / `655` pp. / `10,905,665` PDF B / `2,007,645` UTF-8 B / `1,906,882` chars**, per `notes/novelty-gate2-watch-3.md`).
- **VoR `vor.pdf` (independently verified in G3):** `14` pp., `164,746` PDF B, `46,255` UTF-8 B, `45,057` chars, SHA-256 `30051f39912aed0b763529f46a9eae428fcb73236286a49927b91c1d28a9bba6`. All `/tmp/sim_g3/` temp files deleted after scanning.

## 4. Disclosed Residuals

- **Paywalled / blocked full texts of the `3` direct citers (checked via abstracts/snippets/`search_web` only; no `403`/CF bypassed):** Kahrs (2013) *Acta Inf.* **50**(2):123–156 (`10.1007/s00236-012-0174-y`, `kar.kent.ac.uk/33337/` 0 PDFs), Endrullis–Hendriks–Klop (2012) *TCS* **464**:48–71 (`10.1016/j.tcs.2012.08.018`, `endrullis.de` `403`), and Bahr (2012) PhD thesis (`curis.ku.dk` CF `403`), plus paywalled Bahr (2018) *MSCS* **28**(8):1363–1414 (`10.1017/s0960129518000166`).
- **`OpenAlex` & `DataCite` & `Zenodo` & `zbMATH`:** `OpenAlex` skipped (daily `HTTP 429`); `Zenodo` timed out (`HTTP 0`); `DataCite` returned `HTTP 200` counts `2/1/1` but title-fetch follow-up timed out (`HTTP 0`); `zbMATH` secondary timeouts/`500` (`weak+convergence+infinitary+rewriting` `6/6` `HTTP 200`).
- **Broad / skipped sources:** `LTS` `100/418` (`RTA.2010.311`); `DBLP` (Anubis PoW), `ECCC`, `MathSciNet`, `Google Scholar` skipped.
