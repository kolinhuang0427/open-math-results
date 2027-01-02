# Gate 2 Independent Novelty & Definition Check: `enqvist-venema-calco2017.11-disjunctive-bases`

- **Checked (UTC):** `2027-01-02T00:56:00Z`
- **Verdict:** **`G2_PASS`** (`def_ok=True`) — zero prior proofs, counterexamples, errata, or duplicates found across *CALCO 2017* and *LMCS* **15**(1:30); definitions verified verbatim in both VoR PDFs with **no hidden side condition** excluding $T(S) = S \times S$, $\Lambda = \{\mu, \mu^\partial\}$
- **Target (pre-draft, not yet materialized):** `enqvist-venema-calco2017.11-disjunctive-bases`
- **Sources verified:**
  1. Sebastian Enqvist and Yde Venema, *"Disjunctive Bases: Normal Forms for Modal Logics"*, *CALCO 2017*, *LIPIcs* Vol. **72**, Article **11**, pp. 11:1–11:16 (`doi:10.4230/LIPIcs.CALCO.2017.11`, SHA-256 `832012b211154124cbae35c542da5a18ad9b42e5a9f90f199eac0a34d6d17309`, `16` pp., `48,975` chars, p. 1 footer `Creative Commons License CC-BY`, DataCite `cc by 3.0`).
  2. Sebastian Enqvist and Yde Venema, *"Disjunctive bases: normal forms and model theory for modal logics"*, *Logical Methods in Computer Science* **15**(1:30):30:1–30:38 (`doi:10.23638/LMCS-15(1:30)2019`, `arXiv:1710.10706v7`, submitted `2017-11-01`, **published `2022-08-23`**, `https://lmcs.episciences.org/5313/pdf`, SHA-256 `cfb44250678f306b0ab15b52efca5fdb7016758c555b680b896d2f036179ff46`, `38` pp., `116,011` chars, p. 38 footer & Crossref SPDX `CC BY 4.0`).
- **OpenAlex credits:** `2` billed queries (`W2790839061` and `W2766996479`, plain `filter=cites:<W_id>&include_xpac=true&per-page=200`); `x-ratelimit-remaining: 688` (down from `690` after `0`-credit single-DOI lookups).

## 1. Critical Definition Check (`def_ok=True`)

Verified word-for-word in **both** *CALCO 2017* (pp. 11:3–11:4, p. 11:11) and *LMCS* **15**(1:30) (Defs. 2.3–2.7 pp. 30:5–30:7, p. 30:25):
- **Functor $T$:** Arbitrary covariant endofunctor on $\mathbf{Set}$. $T(S) = S \times S$ is a valid finitary polynomial functor (and preserves both inclusions and weak pullbacks).
- **Predicate lifting (Def. 2.3):** Any natural transformation $\lambda : \check{\mathcal{P}}^n \Rightarrow \check{\mathcal{P}}T$ of finite arity $n$; *monotone* if each component preserves $\subseteq$ in every coordinate; Boolean dual $\lambda^\partial_S(X_1,\dots,X_n) := TS \setminus \lambda_S(S\setminus X_1,\dots,S\setminus X_n)$ *(both PDFs have a benign typo printing $S\setminus X_1$ twice at the end)*.
- **Monotone modal signature $\Lambda$ (Def. 2.4):** Any set of monotone predicate liftings for $T$ closed under Boolean duals. There is **no** restriction to unary liftings, **no** closure under one-step negation, **no** constant requirement, and **no** disjunctive-basis assumption.
- **One-step languages (Def. 2.5):** $\mathrm{Bool}(A)$ (with $\neg$) vs $\mathrm{Latt}(A)$ (negation-free); $1\mathrm{ML}_\Lambda(A)$ (with $\neg$, $\heartsuit_\lambda \bar\pi$ over $\mathrm{Bool}(A)$) vs $1\mathrm{ML}^+_\Lambda(A)$ (negation-free, $\heartsuit_\lambda \bar\pi$ over $\mathrm{Latt}(A)$).
- **Expressive completeness (Def. 2.6):** Every $n$-place lifting $\lambda$ (not necessarily in $\Lambda$) is one-step definable in $1\mathrm{ML}_\Lambda(\{a_1,\dots,a_n\})$.
- **Lyndon completeness (Def. 2.7):** Every **monotone** $n$-place lifting $\lambda$ is one-step definable in $1\mathrm{ML}^+_\Lambda(\{a_1,\dots,a_n\})$.
- **Open question still present in *LMCS* 2022 publication:**
  - *CALCO 2017* p. 11:11 (after Cor. 16): *"We do not know whether expressive completeness entails Lyndon completeness in general, but in the presence of a disjunctive basis, it does: this is a consequence of Theorem 15."*
  - *LMCS* **15**(1:30) p. 30:25 (after Thm. 5.2, before Cor. 5.3): *"Generally, we have no guarantee that expressive completeness entails Lyndon completeness, but in the presence of a disjunctive basis, we do: this is a consequence of Theorem 5.2."*
- **Side-condition check:** $\Lambda = \{\mu, \mu^\partial\}$ on $T(S) = S \times S$ satisfies Definitions 2.3–2.4 verbatim (natural, monotone, dual-closed). Notice also *CALCO* p. 11:3 uses $\Lambda$ for predicate liftings of arbitrary finite arity, matching Def. 2.3.

## 2. Errata, Dedup & External Trackers

- **Dagstuhl *CALCO 2017* landing page (`HTTP 200`):** `0` errata on Article 11 (the 3 matches on `Erratum` belong to a 1999 *APAL* bibliography entry cited in the paper).
- ***LMCS* landing page & Crossref:** `HTTP 200`, `update-to: None`, `0` errata/corrigenda/retractions; OpenAlex `is_retracted: False` on both works.
- **Local dedup:** `RESULTS.md` (`0` collisions; only unrelated `vanbenthem-lmcs2009-mucalc-lindstrom`), `targets/*/TARGET.md` (`0` collisions; same distinct target), `../open-conjectures` (`0`), `watch/snapshots/*.md` (`0`), `hexagonmath/works.json` (`0`), `eulersolve.org` (`0` hits in snapshot).

## 3. Citation Graph (Both Unmerged OpenAlex `W_id`s Checked)

| Source | CALCO 2017 (`W2790839061`) | LMCS 15(1:30) (`W2766996479`) |
| --- | --- | --- |
| OpenAlex (`filter=cites:`) | `3/3` (`1` cr, `rem=689`) | `5/5` (`1` cr, `rem=688`) |
| DataCite / Crossref | DC `cit=0` (`cc by 3.0`) | CR `is-ref=0` (`CC BY 4.0`, `update-to=None`) |
| OpenCitations v2 | `0` | `1` (`10.1007/978-981-16-8759-4_70`, decision tables, unrelated) |
| Semantic Scholar | `3/3` (`APAL` 2019, `LMCS` 2019, UvA-DARE dup) | `3/3` (`2103.01671`, `CSL 2025.5`, Utku Erol Zenodo `25443190`) |
| HAL API | `0` | (`"disjunctive bases" OR "Lyndon completeness"`) |

### Full-Text OA PDFs Extracted and Scanned (Swift PDFKit, `326` pp., `733,134` chars non-source)

1. **Fatemeh Seifan (`2024` UvA PhD thesis, `pure.uva.nl/ws/files/174955175/Thesis.pdf`, `3,700,012` B, `240` pp., `446,136` chars):** Cites `[EV17]` only for disjunctive bases / uniform interpolation; `lyndon` = `4` (intro/bibliography only); `0` hits addressing expressive completeness $\implies$ Lyndon completeness.
2. **Yde Venema (*CSL 2025* invited talk, `LIPIcs.CSL.2025.5`, `527,127` B, `5` pp., `14,785` chars):** `lyndon` = `1` (D'Agostino–Hollenberg 2000 bib); `0` hits on expressive completeness $\implies$ Lyndon completeness.
3. **Marti & Venema (`arXiv:2103.01671`, `2021`, `58` pp., `169,609` chars):** Bibliography citation to *LMCS* **15**(1) only.
4. **Enqvist & Venema (`arXiv:1904.07691v2`, `2019`, *Completeness for Game Logic*, `23` pp., `102,604` chars):** `0` keyword hits.

Other citers screened by metadata/abstract:
- `W7255058910` (Qian Peng & Peiwei Wu, `2026-12-30`, HexagonMath `2612.12849`): *Undecidability of the Alternating Parity Index on Full Binary Trees* — unrelated (abstract checked in `hexagonmath/works.json`).
- `W4213449248` (Redreev et al., `2022`, Springer decision tables, closed) — unrelated.
- `W2908449277` (Enqvist–Seifan–Venema, *APAL* `2019`, `10.1016/j.apal.2018.12.004`, bronze ScienceDirect) — predates *LMCS* `2022-08-23` publication; completeness for coalgebraic $\mu$-calculi with disjunctive bases.

## 4. arXiv API & Web Searches (`2015–2027`)

- **arXiv API (`tools/arxiv_fetch.py query`, zero direct `arxiv.org` HTTP):**
  - `au:Enqvist AND au:Venema`: `5/5` (`1904.07691v2`, `1710.10706v7`, `1704.08637v2`, `1502.07889v1`, `1501.07215v1`).
  - `all:"Lyndon complete" OR all:"Lyndon completeness"`: `1` (unrelated hyperbolic groups `0904.2423v4`).
  - `all:"disjunctive basis" OR all:"disjunctive bases"`: `3` (`1710.10706v7` + 2 unrelated robotics/bilevel papers).
  - `au:Seifan`: `5/5` (all checked; uniform interpolation / completeness / bisimulation invariance).
- **Web searches (6 queries):** Checked Enqvist–Venema *LMCS* **15**(1:30), Lyndon completeness vs expressive completeness in coalgebraic modal logic, Enqvist/Venema/Marti/Seifan `2015–2027`, ILLC eprints (`PP-2017-05`), Schröder/Pattinson/Marti–Venema, and Santocanale–Venema. Zero prior counterexamples or resolutions surfaced.

## 5. Honest Residuals

- **Zenodo `HTTP 429` (not bypassed):** Both **Utku Erol (2026)** preprints citing *LMCS* **15**(1:30) — `W7246428126` (`2026-12-06`, `doi:10.5281/zenodo.24903754`, *"Thresholds are not enough: disjunctive bases and completeness for probabilistic $\mu$-calculi with linear inequalities"*) and S2-found `doi:10.5281/zenodo.25443190` (*"Two weights and no third: threshold probability logic, forgetting, and the price of definability"*) — returned `HTTP 429` on PDF download and should be checked at Gate 3 if this draft is promoted.
- **Paywalled / bronze / rate-limited items:** Enqvist–Seifan–Venema *APAL* `2019` (`10.1016/j.apal.2018.12.004`, bronze ScienceDirect, not fetched), Redreev et al. `2022` (closed), Semantic Scholar `ARXIV:1710.10706` (`429`), Zenodo broad keyword noise (`112` total, top `5` unrelated), and DBLP (skipped, Anubis bot gate).
